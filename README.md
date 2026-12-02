<p align="center">
  <img src="https://img.shields.io/badge/TgBot%40XiaoMao-ProVersion-blue?style=for-the-badge" alt="version" />
  <img src="https://img.shields.io/badge/%E6%88%90%E6%9C%AC-%E5%AE%8C%E5%85%A8%E5%85%8D%E8%B4%B9-brightgreen?style=for-the-badge" alt="free" />
  <img src="https://img.shields.io/badge/Google%20Apps%20Script-Platform-orange?style=for-the-badge" alt="platform" />
  <img src="https://img.shields.io/badge/Telegram-Bot%20API-blue?style=for-the-badge" alt="botapi" />
  <img src="https://img.shields.io/badge/%E5%86%92%E7%83%9F%E6%B5%8B%E8%AF%95-634%20passed-success?style=for-the-badge" alt="tests" />
  <img src="https://img.shields.io/badge/%E5%8F%AF%E5%AE%89%E5%85%A8%E5%BC%80%E6%BA%90-%E2%9C%93-important?style=for-the-badge" alt="opensource" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="license" />
</p>

<h1 align="center">🤖 TgBot@XiaoMao</h1>

<p align="center">
基于 <b>Google Apps Script</b> 的 Telegram 机器人 · 完全免费 · 长期维护<br />
仓库：<a href="https://github.com/xiaomaoJT/TgBot">github.com/xiaomaoJT/TgBot</a>
</p>

------------

> ## 👋 这是什么
>
> 一个跑在 **Google Apps Script（GAS）** 上的 Telegram 机器人：用免费额度实现**超级群管**、**多源接口查询**、**多模型 AI 对话 / 干活**、**频道监听与关键词推送**、**富消息 / 临时消息**、**中英文切换**，以及按链接读取并下载**受保护频道视频**的 MTProto 通道。
>
> 仓库里目前有两套可并存、可回滚的代码：
> - 🌟 **`MaoBot@ProVersion`（重构版）** —— 本仓库的**首选版本**，建议所有人从这里开始。修掉官方版的真 Bug、淘汰失效接口、把 Telegram 官方能力真正用起来，并补齐 AI / 频道 / 消息外观 / MTProto 四块能力层。
> - 🧱 `MaoBot@OfficialVersion`（正式版 V1.74）—— 稳定维护的模块化版本，作为**兜底与对照**保留。

<p align="center">
<b>📌 新用户直接看 Pro 版本即可；数据表结构 100% 兼容，可从官方版平滑迁移。</b>
</p>

------------

## 🌟 推荐版本：ProVersion（重构版）

> 在官方版 `MaoBot@OfficialVersion`（V1.74）基础上做的一次**结构性重构**：修 Bug、换失效接口、把官方能力用起来，把「消息外观」与「指令管理」收敛成可维护的两层；再补上**多模型 AI**、**频道监听与关键词推送**、**富消息 / 临时消息**、**受保护内容 MTProto 通道**四块能力，以及完整的**热更新**链路。
>
> 原版目录**完整保留、未做任何改动**，两个版本可并存、可随时回滚。

**当前规模**：15 个模块（含 Secrets.gs）· 约 14263 行 · 634 项冒烟测试全绿 · 590 处顶层声明 0 重复

### ✨ 核心亮点

| # | 亮点 | 说明 |
|:-:|:-----|:-----|
| 1 | 🐞 **18 处真 Bug 根治** | 入群检测从未生效、回调按钮一直转圈、关键字误触发管理指令、超长消息丢失、重复回复… 全部修掉 |
| 2 | 🔌 **失效接口 → 多源故障转移** | 不再绑死单域名，任一源挂了自动切下一源，全挂也友好提示而非「机器人哑掉」 |
| 3 | 🧠 **多模型 AI 能力层** | 12 家免费模型注册表 + 故障转移 + 配额保护；对话 / 摘要 / 写码 / 润色 / 看图 / 群聊总结 / 待办提取 |
| 4 | 📡 **频道监听 · 查询 · 关键词推送** | 订阅频道、历史检索、命中关键词自动转发到群，单帖最多推 5 个目标 |
| 5 | ⭐ **富消息 + 临时消息** | 真表格卡片；群内查询「只看得到自己的结果」不刷屏；定时自动消失替代手工删消息 |
| 6 | 🔓 **受保护内容 / MTProto 通道** | 按频道消息链接下载「禁止保存」的视频，以新消息回传、长按即可保存（仅限你有权访问的内容） |
| 7 | 🌐 **中英文切换 i18n** | 按聊独立切换，英文为代码内预置文案，**不调用任何翻译接口**；群聊仅管理员可改，防滥用 |
| 8 | 🔗 **热更新链路（四条路）** | 远端清单 → 在线覆盖 → 自动发版；改完代码一行 `bash Tools/push.sh` 同步到 GAS |
| 9 | 🏗 **两个结构性改进** | ① 1 个调度器 + 任务队列（解除 GAS 触发器上限）② 声明式指令注册表（加指令改一处） |
| 10 | 🩹 **Webhook 302 真因根治 + 自愈** | `doPost` 直接 200 不再重定向；`/mode` 手动切 polling / webhook；只读 `?op=diag` 端点排障 |
| 11 | 🎯 **指令体验精细化** | 输入联想覆盖 `/app` `/free`；群聊精确识别 `@Xiao_MaoMao_bot`、主人消息不误删、裸指令给提示、help 重排 |
| 12 | 🔐 **密钥外移 Secrets.gs（可安全开源）** | 真实密钥移出 `Params.gs`，clone 后 `cp Secrets.gs.example Secrets.gs` 填值即可 |

> 完整修正清单见 **[Pro 版源码解析](./Apps%20Script/MaoBot%40ProVersion/README.md)**，变更记录见 **[CHANGELOG](./Apps%20Script/MaoBot%40ProVersion/CHANGELOG.md)**。

### 🚀 Pro 版本部署（三步）

```text
① 复制 Modules/ 下全部 .gs 文件 + appsscript.json 到你的 GAS 项目
② 改 Modules/Secrets.gs 里的 EXECID / BOTID / KingId / botIdAlone
   （真实密钥所在，被 .gitignore 排除；clone 后：cp Modules/Secrets.gs.example Modules/Secrets.gs）
③ 依次运行两个函数：initDatabase() → onBotInit()
```

`onBotInit()` 会自动完成：建表 → 自检 → 注册命令菜单 → 安装调度器 → 绑定 Webhook。

👉 **图文 / 视频部署教程见 [Pro 版 COURSE.md](./Apps%20Script/MaoBot%40ProVersion/COURSE.md)**

------------

## 🧩 能力全景

### 🔍 查询与工具
`/weather` 天气 · `/hot` 热榜 · `/app` 免费兑换码（SU 注册态每人每天 3 次）· `/free` 免费查询（不限额、默认趋势 T）· `/ip` · `/phone` · `/calc`（手写解析器，不用 `eval`）· `/tr` 翻译 · `/short` 短链 · `/qr` 二维码 · `/img` 生图 · `/t` 时间 · `/file` · `/encode` · `/poll` 投票

### 🧠 多模型 AI
`/ai` 多轮对话 · `/sum` 摘要 · `/ask` 提问 · `/code` 写码排错 · `/polish` 润色 · `/see` 看图 · `/digest` 群聊总结 · `/todo` 待办提取 · `/models` 模型与额度

### 📡 频道
`/ch`（列表）`add` `del` `key` `on` `off` `test` `log` —— 订阅频道、查历史、关键词命中自动转发，推送卡片带「查看原帖」「暂停监听」按钮。

### 🎛 群管与自动化
`/info` `/stat` `/top` `/rules` `/topic` · `/manage` `/ban` `/kick` `/mute` `/warn` `/purge` `/invite` `/settings` `/auth`（权限管理）· `/say`（主人代发 / 回复）· 敏感词 DFA 过滤 · 反刷屏 · 入群按钮验证 · 警告累计自动移出 · 群级功能开关面板 · 每日维护。主人与 Telegram 系统号 777000 的消息**永不误删**。

### 🔓 受保护内容 / MTProto 通道
`/probe <链接>` Bot API 实测转发 / 复制可行性 · `/probe mt <链接>` 本地 MTProto 只读诊断 · `/probe mt <链接> --send` 下载并以新消息发回原聊天（长按保存）· `/mtkey` 取 worker 配置 · `/session set|show|clear` 管理用户账号 session。GAS 只下单收结果，真正的读取 / 下载在本机 `Tools/mtprobe.py --worker`（Pyrogram）执行。教程见 [COURSE.md 第十课](./Apps%20Script/MaoBot%40ProVersion/COURSE.md)。

### 🛠 主人维护
`/health` `/webhook` `/sync` `/reload` `/push` `/word` `/kw` `/db` `/king` `/mode` `/apicheck` · `doGet?op=diag&key=...` 只读诊断 · Webhook 密钥自管理 · 本地 634 项冒烟测试（`bash Tests/run.sh`，不联网、不耗配额）。

------------

## 🧭 快速导航

### 🌟 Pro 版本（推荐首选）

- 📘 [Pro 版源码解析](./Apps%20Script/MaoBot%40ProVersion/README.md) —— 架构、模块清单、修正的问题清单
- 🚀 [Pro 版部署教程（图文）](./Apps%20Script/MaoBot%40ProVersion/COURSE.md) ✅ —— 含第十课「受保护内容与 MTProto 通道」
- 🗂️ [Pro 版数据表说明](./Apps%20Script/MaoBot%40ProVersion/DB/COURSE.md)
- 🖼️ [Pro 版功能概览（图文 / 长图）](./Apps%20Script/MaoBot%40ProVersion/%E5%8A%9F%E8%83%BD%E6%A6%82%E8%A7%88.md)
- 📝 [Pro 版更新日志 CHANGELOG](./Apps%20Script/MaoBot%40ProVersion/CHANGELOG.md)

### 🧱 官方版（稳定维护 · 兜底对照）

- 📘 [官方版源码解析](./Apps%20Script/MaoBot%40OfficialVersion/README.md)
- 🚀 [官方版部署教程（图文）](./Apps%20Script/MaoBot%40OfficialVersion/COURSE.md) ✅
- 🗂️ [官方版数据表说明](./Apps%20Script/MaoBot%40OfficialVersion/DB/COURSE.md)

### 📚 仓库其他资源

- 📖 [仓库资源更新日志 UPDATELOG](./UPDATELOG.md) —— 小版本模块更新说明
- 🤝 [贡献指南 CONTRIBUTING](./CONTRIBUTING.md) —— 想提 PR 先看这份（模块登记、查重、本地测试）
- 📄 [开源许可 LICENSE (MIT)](./LICENSE)
- 🚗 [测试版部署教程（一体化，已停止维护）](./COURSE.md)

------------

## 📂 目录构成

+ 📁 [Apps Script](./Apps%20Script) **总目录**
  + 🌟 **MaoBot@ProVersion** —— 🆕 重构版「模块化 + 多源容错 + 官方能力全接入 + MTProto 通道」**（推荐）**
    + **Modules** —— 15 个模块（配置 / 密钥 / 工具 / 基建 / i18n / TG API / UI / 接口 / AI / 频道 / 热更新 / 指令 / 群管 / 调度 / 入口）
    + **Tools** —— 本地构建脚本（build / push / verify / MTProto worker）
    + **Tests** —— 本地冒烟测试（Node 运行，不联网、不耗配额）
    + **DB** —— 数据表结构说明
    + **deploy** —— 热更新清单
  + 🧱 **MaoBot@OfficialVersion** —— 小帽机器人正式版「模块化部署（持续更新）」
    + **Modules** —— 模块化代码
    + **DB** —— 初始化数据表
  + 🛑 **MaoBot@BetaVersion** —— 测试版「一体化部署（停止维护）」
  + 📁 配置图解 / BotTest（BaseBot / HighBot 示例）

> ⚠️ 自正式版 V1.00 起，Beta 测试版已停止维护。官方版 `MaoBot@OfficialVersion` 继续保留可用；需要更完善的功能与更稳的架构，**建议迁移到 `MaoBot@ProVersion`**——数据表结构 100% 兼容，可平滑迁移。

------------

## 🎟 XiaoMao 频道 · 群组

<div align="center">
<a href="https://t.me/ListenToMao" target="_blank">
<img src="https://img.shields.io/badge/Telegram-XiaoMao频道-blue" alt="channel" style="margin-bottom: 5px;" />
</a>
<a href="https://t.me/hSuMjrQppKE5MWU9" target="_blank">
<img src="https://img.shields.io/badge/Telegram-XiaoMao群聊-red" alt="group" style="margin-bottom: 5px;" />
</a>
<a href="https://t.me/Xiao_MaoMao_bot" target="_blank">
<img src="https://img.shields.io/badge/Robot-XiaoMaoBot-orange" alt="bot" style="margin-bottom: 5px;" />
</a>
<a href="https://github.com/xiaomaoJT/xiaomaoJT/blob/main/photo/qrcode.jpg?raw=true" target="_blank">
<img src="https://img.shields.io/badge/WeChat-小帽集团-green" alt="wechat" style="margin-bottom: 5px;" />
</a>
</div>

------------

## 📄 许可

本项目以 **MIT 许可** 开源，全文见 [LICENSE](./LICENSE)。

一句话读完：你可以**自由使用、复制、修改、合并、发布、分发、再许可、销售**，包括商用；唯一要求是**保留版权声明与许可声明**。软件按「现状」提供，**不附带任何担保**。

> 注：MIT 允许他人将本项目（含修改后的版本）用于商业用途。若你希望限制商用，需自行更换许可（如 AGPL-3.0），作者本人不做此限制。

## 🎟️ 声明

- **学习与研究**：本项目用于实践 Telegram Bot 与 Google Apps Script 开发，作者不保证其合法性、准确性、有效性，请结合所在地法律法规自行判断是否适用。
- **合规责任自负**：请勿将本项目用于任何违法用途。使用本项目部署的机器人所产生的全部内容与后果，由部署者自行承担。
- **第三方服务**：本项目依赖 Telegram Bot API、Google Apps Script 及若干公开接口，其可用性、配额与条款由对应服务方决定；由此导致的服务中断、封禁或数据损失，作者不承担责任。
- **凭据安全**：Bot Token、表格 ID、Webhook 地址等凭据全部由部署者自行持有与保管，因凭据泄露导致的后果由部署者承担。
- **隐私**：本项目不主动收集用户数据；`/calc`、AI 指令等会把必要内容发往对应第三方接口，请在使用前自行评估。
- **无担保**：软件按「现状」提供，作者对使用或无法使用本软件造成的任何直接或间接损失概不负责。
- **权利通知**：若任何单位或个人认为本项目内容侵犯其权利，请提供身份证明与权属证明，作者将在核实后删除相关内容。

<p align="center">
⚠️ 源码开发不易，使用引用请注明出处 · <b>@XiaoMao</b>
</p>
