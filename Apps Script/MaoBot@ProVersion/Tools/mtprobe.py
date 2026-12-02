#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MTProto 频道诊断探针 —— bot token + api_id/api_hash 版本

用途：验证「bot 不加入频道」时，能否用 MTProto 按 t.me 链接读取公开频道的
      历史消息、拿到媒体、并成功下载（即绕过 Bot API 的成员/预览限制）。

为什么需要本地脚本：
  GAS 环境跑不了 MTProto —— 它需要 TCP/WebSocket 长连接 + AES-256/RSA 加密，
  而 GAS 只有 UrlFetchApp（HTTPS 短请求），Utilities 也没有 AES/RSA 加密。
  所以真正的 MTProto 调用放在你自己的 Mac 上，GAS 只负责下单和收结果。

安装（一次）：
  python3 -m pip install pyrogram tgcrypto

配置（二选一）：
  ① 环境变量：TG_API_ID / TG_API_HASH / TG_BOT_TOKEN
  ② 同目录 mtprobe.local.json（已被 .gitignore 排除）：
     {"api_id": 123456, "api_hash": "...", "bot_token": "..."}

用法：
  # 诊断（只读取信息 + 试下载前 256KB，不落整文件）
  python3 Tools/mtprobe.py https://t.me/zukong_tv/34632

  # 完整下载视频到当前目录（验证「禁止保存」能否绕过）
  python3 Tools/mtprobe.py https://t.me/zukong_tv/34632 --download

  # 把完整视频作为新消息发回自己的「收藏夹」(Saved Messages)， Telegram 里直接可存
  # 注意：bot token 身份会发到 bot 自己的收藏夹（你看不到），需用户账号 session
  python3 Tools/mtprobe.py https://t.me/zukong_tv/34632 --send

  # 轮询 GAS 任务队列（配合 /probe mt 指令）
  python3 Tools/mtprobe.py --worker

  # 端到端闭环（推荐）：Telegram 私聊发 /probe mt 链接 --send，
  # worker 下载后把媒体作为新消息发回原聊天，长按即可保存
  python3 Tools/mtprobe.py --worker

  # 引导生成「用户账号 session」（配合 /session 指令，非必需）
  python3 Tools/mtprobe.py --login

隐私：api_hash / bot_token / session 只在本机，绝不打印、不上传、不写日志。
"""

import asyncio
import json
import os
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONF_PATH = HERE / "mtprobe.local.json"

LINK_RE = re.compile(
    r"(?:https?://)?(?:www\.)?t\.me/([A-Za-z0-9_]+)/(\d+)", re.I
)


def load_config():
    """读配置：文件优先，环境变量兜底。失败给出人话提示。"""
    cfg = {}
    if CONF_PATH.exists():
        try:
            cfg = json.loads(CONF_PATH.read_text(encoding="utf-8"))
        except Exception as e:
            die("配置文件 %s 解析失败：%s" % (CONF_PATH, e))

    def pick(key, env):
        v = cfg.get(key) or os.environ.get(env)
        if v is None or v == "":
            return None
        return v

    api_id = pick("api_id", "TG_API_ID")
    api_hash = pick("api_hash", "TG_API_HASH")
    bot_token = pick("bot_token", "TG_BOT_TOKEN")
    webapp = pick("webapp_url", "MT_WEBAPP_URL")
    worker_key = pick("worker_key", "MT_WORKER_KEY")

    if not api_id or not api_hash or not bot_token:
        die(
            "缺少 api_id / api_hash / bot_token。\n"
            "  方式①：在 %s 写 {\"api_id\":..., \"api_hash\":\"...\", \"bot_token\":\"...\"}\n"
            "  方式②：设环境变量 TG_API_ID / TG_API_HASH / TG_BOT_TOKEN\n"
            "  api_id/hash 去 https://my.telegram.org/apps 申请（要手机号）。" % CONF_PATH
        )
    try:
        api_id = int(api_id)
    except (ValueError, TypeError):
        die("api_id 必须是数字，收到：%r" % api_id)

    return {
        "api_id": api_id,
        "api_hash": str(api_hash),
        "bot_token": str(bot_token),
        "webapp_url": str(webapp or "").strip(),
        "worker_key": str(worker_key or "").strip(),
    }


def die(msg):
    print("[配置错误] " + str(msg), file=sys.stderr)
    sys.exit(2)


def parse_link(raw):
    m = LINK_RE.search(str(raw or ""))
    if not m:
        return None
    return "@" + m.group(1), int(m.group(2))


def make_client(cfg, name="mtprobe", string_session=None):
    """登录 MTProto：优先用用户账号 session，否则用 bot token。

    - bot token：不需要手机号，但读公开频道历史有不确定性（正是要验证的点）；
    - 用户账号 session：确定能读公开频道，来自 `python3 Tools/mtprobe.py --login`
      生成、并经 bot 的 /session set 存进 GAS 的字符串。
    """
    from pyrogram import Client

    kwargs = dict(
        api_id=cfg["api_id"],
        api_hash=cfg["api_hash"],
        workdir=str(HERE),
        silent=True,
    )
    if string_session:
        # Pyrogram v2 原生支持：session_string= 会加载为内存会话
        kwargs["session_string"] = str(string_session)
    else:
        kwargs["bot_token"] = cfg["bot_token"]
    return Client(name, **kwargs)


async def probe(client, chat, mid, download=False, send=False,
                send_chat_id=None, bot_token=None, identity="bot token", meta=None):
    """核心诊断：读消息 → 看媒体 → 试下载 → 可选落盘/回传。

    send_chat_id + bot_token 同时给出时，下载完成后走 Bot API sendDocument
    把媒体作为「无保护的新消息」发回原聊天 —— 这才是从 Telegram 指令触发的
    完整闭环（诊断文本 → 下载 → 用户长按保存），不受 bot 是否加入源频道影响。
    meta 用于把 sent 状态回传 GAS，结果卡片据此区分「诊断」和「下载回传」。
    """
    if meta is None:
        meta = {}
    out = []
    out.append("=== MTProto 诊断（%s）===" % identity)
    out.append("目标：%s / #%d" % (chat, mid))

    # ① 按消息 ID 读历史消息 —— 这是 Bot API 完全做不到的一步
    try:
        msg = await client.get_messages(chat, mid)
    except Exception as e:
        out.append("❌ get_messages 失败：%s" % short(e))
        out.append("   可能原因：频道是私有/需加入，或当前身份被限制读该频道。")
        return out

    if not msg or getattr(msg, "empty", False):
        out.append("❌ 消息为空（读不到）。")
        out.append("   公开频道按理应能读到；若确认链接无误，可试试用户账号 session。")
        return out

    out.append("✅ get_messages 成功：消息 #%s" % msg.id)

    media = (
        getattr(msg, "video", None)
        or getattr(msg, "document", None)
        or getattr(msg, "animation", None)
        or getattr(msg, "photo", None)
    )
    if not media:
        out.append("ℹ️ 该消息没有可下载媒体（纯文本/相册？）。")
        cap = getattr(msg, "caption", None) or getattr(msg, "text", "") or ""
        out.append("   文本预览：" + cap[:120].replace("\n", " "))
        return out

    fname = getattr(media, "file_name", "") or "media"
    size = int(getattr(media, "file_size", 0) or 0)
    out.append("✅ 拿到媒体：%s（%.1f MB）" % (fname, size / 1048576.0))

    # ② 试下载 —— 「禁止保存」挡不挡，就看这一步
    #    先下到内存判断可行性，避免一上来就落大文件
    try:
        path = await asyncio.wait_for(
            client.download_media(msg, in_memory=True),
            timeout=180,
        )
        if path is None:
            out.append("❌ download_media 返回空。")
            return out
        got = len(path.getbuffer())
        out.append("✅ download_media 成功：实际 %.1f MB（受保护内容也能下）" % (got / 1048576.0))
    except asyncio.TimeoutError:
        out.append("❌ 下载超时（>180s），可能文件太大或网络慢。")
        return out
    except Exception as e:
        out.append("❌ download_media 失败：%s" % short(e))
        return out

    # Bot API 通过 bot 上传的单文件上限是 50MB；超过时只能落盘，不能回传聊天
    too_big = got > 50 * 1024 * 1024

    # ③ 落盘：显式 --download，或回传超限时的兜底
    if download or (send_chat_id and too_big):
        try:
            safe = re.sub(r"[^A-Za-z0-9._-]", "_", fname)[:120] or "media"
            dest = Path.cwd() / safe
            dest.write_bytes(path.getbuffer())
            out.append("💾 已保存：%s" % dest)
            if send_chat_id and too_big:
                out.append("ℹ️ 超过 Bot API 单文件 50MB 上限，无法发回聊天；文件已在 worker 本机。")
                meta["sent"] = False
        except Exception as e:
            out.append("❌ 落盘失败：%s" % short(e))

    # ④ 回传：优先发回原聊天（--send 任务），否则发到收藏夹（本地手动 --send）
    if send_chat_id and bot_token and not too_big:
        try:
            ok = send_via_bot_api(
                bot_token, send_chat_id, path.getbuffer(), fname,
                "MTProto 重传：%s/#%d" % (chat, mid),
            )
            meta["sent"] = bool(ok)
            out.append("📤 已发回原聊天，Telegram 里长按即可保存。" if ok
                       else "❌ Bot API 回传失败，详见 worker 控制台。")
        except Exception as e:
            meta["sent"] = False
            out.append("❌ Bot API 回传失败：%s" % short(e))
    elif send and not send_chat_id:
        if identity == "bot token":
            out.append("⚠️ 当前是 bot token 身份，--send 发到的是 bot 自己的收藏夹（你看不到）。")
            out.append("   想发到你的收藏夹请用用户账号 session；或用 /probe mt 链接 --send 回传聊天。")
        try:
            await client.send_document(
                "me",
                path,
                file_name=fname,
                caption="MTProto 重传：%s/#%d" % (chat, mid),
            )
            out.append("📤 已发到收藏夹（Saved Messages），去 Telegram 里长按即可保存。")
            meta["sent"] = True
        except Exception as e:
            out.append("❌ 发回收藏夹失败：%s" % short(e))

    return out


def send_via_bot_api(token, chat_id, data, filename, caption=""):
    """用 bot token 把媒体发回指定聊天（multipart/form-data，仅标准库）。

    媒体内容来自 worker 本机下载，GAS 全程不接触文件；发出去的是全新消息，
    不带源频道的 has_protected_content 标记，Telegram 里长按即可保存。
    """
    import io
    import uuid
    import urllib.request

    boundary = "----MaoBot" + uuid.uuid4().hex
    buf = io.BytesIO()
    safe = re.sub(r"[^A-Za-z0-9._-]", "_", str(filename or "media"))[:120] or "media"

    def add_field(name, value):
        chunk = ("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n"
                 % (boundary, name, value))
        buf.write(chunk.encode("utf-8"))

    add_field("chat_id", str(chat_id))
    if caption:
        add_field("caption", caption)
    buf.write(("--%s\r\nContent-Disposition: form-data; name=\"document\"; "
               "filename=\"%s\"\r\nContent-Type: application/octet-stream\r\n\r\n"
               % (boundary, safe)).encode("utf-8"))
    buf.write(data)
    buf.write(("\r\n--%s--\r\n" % boundary).encode("utf-8"))

    req = urllib.request.Request(
        "https://api.telegram.org/bot%s/sendDocument" % token,
        data=buf.getvalue(),
        headers={"Content-Type": "multipart/form-data; boundary=%s" % boundary},
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        res = json.loads(r.read().decode("utf-8", "replace"))
    return bool(res.get("ok"))


def short(e):
    s = str(e).replace("\n", " ").strip()
    return s[:160] if len(s) > 160 else s


async def do_one(cfg, raw, download=False, send=False):
    p = parse_link(raw)
    if not p:
        die("链接解析失败，需要形如 https://t.me/channel/123 的格式；收到：%r" % raw)
    client = make_client(cfg)
    async with client:
        lines = await probe(client, p[0], p[1], download=download, send=send)
    print("\n".join(lines))


# ---------------------------------------------------------------------------
# 用户账号 session 引导：验证码交互在本地完成，session 字符串由调用方存 GAS
# ---------------------------------------------------------------------------
async def do_login(cfg):
    """交互式登录用户账号，成功后打印 StringSession（供 GAS 存储）。"""
    from pyrogram import Client

    phone = input("手机号（含国家码，如 +8613800138000）：").strip()
    client = Client(
        "mtuser",
        api_id=cfg["api_id"],
        api_hash=cfg["api_hash"],
        phone_number=phone,
        workdir=str(HERE),
    )
    async with client:
        # Pyrogram 2.x 的 start() 会自己处理验证码/2FA 交互
        await client.start()
        me = await client.get_me()
        session = await client.export_session_string()
        print("\n✅ 登录成功：%s（id=%s）" % (me.first_name or "", me.id))
        print("下面这串就是 session，请复制粘贴给 bot 的 /session 指令保存：")
        print("----- SESSION BEGIN -----")
        print(session)
        print("----- SESSION END -----")
        print("⚠️ 它等同于你的账号密码，别发给任何人、别贴公开群。")


# ---------------------------------------------------------------------------
# worker 模式：轮询 GAS 任务端点，执行诊断，回传结果
# ---------------------------------------------------------------------------
def http_json(url, payload=None, timeout=60):
    """标准库 HTTPS 请求（不引入 requests，减少依赖）。"""
    import urllib.request
    import urllib.parse

    data = None
    headers = {"Accept": "application/json"}
    if payload is not None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = "application/json; charset=utf-8"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read().decode("utf-8", "replace")
    try:
        return json.loads(raw)
    except Exception:
        return {"ok": False, "raw": raw[:400]}


async def do_worker(cfg, once=False):
    if not cfg["webapp_url"] or not cfg["worker_key"]:
        die("worker 模式需要 webapp_url 和 worker_key（写在 %s 或环境变量）" % CONF_PATH)

    base = cfg["webapp_url"].rstrip("/")
    pull_url = base + "?op=mtpull&key=" + urllib_quote(cfg["worker_key"])
    result_url = base + "?op=mtresult&key=" + urllib_quote(cfg["worker_key"])
    session_url = base + "?op=mtsession&key=" + urllib_quote(cfg["worker_key"])

    # 优先用主人通过 /session set 存的用户账号 session（确定能读公开频道）；
    # 没存则用 bot token（待验证）。启动时拉一次，运行中可用 /session 更新后重启。
    session_str = ""
    try:
        sess = http_json(session_url)
        if sess.get("ok") and sess.get("session"):
            session_str = str(sess["session"])
            print("[worker] 已加载 GAS 里的用户账号 session（长度 %d）" % len(session_str))
    except Exception as e:
        print("[worker] 拉 session 失败，回退 bot token：%s" % short(e))

    client = make_client(cfg, "mtworker", string_session=session_str or None)
    identity = "用户账号" if session_str else "bot token"
    print("[worker] 启动（%s），等待任务（Ctrl+C 停止）…" % identity)
    print("[worker] 改了 /session set 之后需要重启本进程才会换身份。")
    async with client:
        while True:
            try:
                task = http_json(pull_url)
            except Exception as e:
                print("[worker] 拉任务失败：%s" % short(e))
                await asyncio.sleep(15)
                continue

            if not task.get("ok") or not task.get("task"):
                if once:
                    return
                await asyncio.sleep(5)
                continue

            t = task["task"]
            tid = t.get("id")
            raw = t.get("link", "")
            # GAS 同时写 extra 子对象和顶层字段；这里兼容两种读法，
            # 避免「GAS 写 extra、worker 读顶层」造成 --send 永远不生效
            ex = t.get("extra") or {}
            want_download = bool(ex.get("download") or t.get("download"))
            want_send = bool(ex.get("send") or t.get("send"))
            print("[worker] 接单 %s：%s（%s）" % (tid, raw, "下载回传" if want_send else "诊断"))
            p = parse_link(raw)
            meta = {}
            if not p:
                lines = ["❌ 链接解析失败：" + raw]
            else:
                lines = await probe(
                    client, p[0], p[1],
                    download=want_download,
                    send=want_send,
                    send_chat_id=(t.get("chatId") if want_send else None),
                    bot_token=cfg["bot_token"],
                    identity=identity,
                    meta=meta,
                )
            try:
                http_json(result_url, {
                    "id": tid,
                    "chatId": t.get("chatId"),
                    "lines": lines,
                    "identity": identity,
                    "sent": bool(meta.get("sent")),
                })
                print("[worker] 已回传结果 %s" % tid)
            except Exception as e:
                print("[worker] 回传失败：%s" % short(e))


def urllib_quote(s):
    import urllib.parse
    return urllib.parse.quote(str(s), safe="")


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    cfg = load_config()

    if args[0] == "--worker":
        asyncio.run(do_worker(cfg))
        return
    if args[0] == "--login":
        asyncio.run(do_login(cfg))
        return

    download = "--download" in args
    send = "--send" in args
    raw = next((a for a in args if not a.startswith("--")), None)
    if not raw:
        die("请给出 t.me 消息链接。")
    asyncio.run(do_one(cfg, raw, download=download, send=send))


if __name__ == "__main__":
    main()
