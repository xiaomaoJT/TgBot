<p align="right">
  <b>中文</b> · <a href="./README_EN.md">English</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/TgBot%40XiaoMao-ProVersion-blue?style=for-the-badge" alt="version" />
  <img src="https://img.shields.io/badge/%E6%88%90%E6%9C%AC-%E5%AE%8C%E5%85%A8%E5%85%8D%E8%B4%B9-brightgreen?style=for-the-badge" alt="free" />
  <img src="https://img.shields.io/badge/Google%20Apps%20Script-Platform-orange?style=for-the-badge" alt="platform" />
  <img src="https://img.shields.io/badge/%E5%86%92%E7%83%9F%E6%B5%8B%E8%AF%95-634%20passed-success?style=for-the-badge" alt="tests" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="license" />
</p>

<h1 align="center">🤖 TgBot@XiaoMao</h1>

<p align="center">
<b>免费、稳定、持续更新的 Telegram 机器人</b><br />
基于 Google Apps Script · 群管 / AI / 频道 / 受保护内容下载 一体化<br />
<a href="https://github.com/xiaomaoJT/TgBot">github.com/xiaomaoJT/TgBot</a>
</p>

------------

## 🎯 核心亮点

### 1️⃣ 零成本、开箱即用
不需要服务器，用 **GAS 免费额度**就能跑。三步部署完自动建表、注册命令、绑定 Webhook；Webhook 302 老问题已根治，改完代码 `bash Tools/push.sh` 一行热更新，**长期稳定维护中**。

### 2️⃣ 一个 Bot，既是群管也是 AI 助手
敏感词 DFA 过滤、反刷屏、入群验证、警告累计自动移出、权限管理… 群管全套；同时接了 **12 家免费大模型**（自动故障转移 + 配额保护），对话、摘要、写码、润色、看图、群聊总结都能干。换接口、查天气热榜、生图、翻译等常用指令也都在同一个 Bot 里。

### 3️⃣ 频道订阅与关键词自动推送
订阅公开频道、检索历史消息，按「频道 × 关键词 × 目标会话」命中即转发到群，单帖最多推 5 个目标。富消息出真表格，查询类结果走**临时消息**——只有提问的人看得见，群里不刷屏。

### 4️⃣ 受保护视频，按链接下载并保存
Bot API 做不到的事它来做：发一条频道消息链接，本机 MTProto worker 读取并下载媒体，再以**新消息发回原聊天**，Telegram 里长按即可保存。仅限你本来就有权访问的内容，个人留存，不二次分发。

> **工程底色**：15 个模块 · 约 14263 行 · 634 项冒烟测试全绿 · 590 处顶层声明 0 重复。18 处真 Bug 根治、中英文切换、密钥外移、Webhook 自愈、声明式指令表——详细清单见 [源码解析](./Apps%20Script/MaoBot%40ProVersion/README.md)。

------------

## 🧩 能力速览

| 类别 | 能做什么 | 代表指令 |
|:-----|:---------|:---------|
| 查询 / 工具 | 天气、热榜、兑换码、免费查询、翻译、短链、二维码、计算器、生图 | `/weather` `/hot` `/app` `/free` `/tr` `/calc` `/img` |
| AI | 多模型对话、摘要、提问、写码、润色、看图、群聊总结、待办提取 | `/ai` `/sum` `/ask` `/code` `/see` `/digest` `/models` |
| 频道 | 订阅、历史检索、关键词命中自动转发 | `/ch add` `/ch log` `/ch key` |
| 群管 | 封禁 / 踢出 / 禁言 / 警告 / 置顶 / 批量删 / 权限管理 / 主人代发 | `/manage` `/ban` `/warn` `/purge` `/auth` `/say` |
| 受保护内容 | 频道链接诊断 → MTProto 下载 → 回传可保存媒体 | `/probe` `/probe mt --send` `/mtkey` `/session` |
| 维护 | 健康检查、热更新、密钥管理、排障诊断 | `/health` `/push` `/reload` `/webhook` `/mode` |

------------

## 🚀 三步开始

```text
① 复制 Modules/ 下全部 .gs 文件 + appsscript.json 到你的 GAS 项目
② 改 Modules/Secrets.gs 里的 EXECID / BOTID / KingId / botIdAlone
   （真实密钥所在，被 .gitignore 排除；clone 后：cp Modules/Secrets.gs.example Modules/Secrets.gs）
③ 依次运行两个函数：initDatabase() → onBotInit()
```

`onBotInit()` 会自动建表 → 自检 → 注册命令菜单 → 安装调度器 → 绑定 Webhook。

👉 [图文部署教程](./Apps%20Script/MaoBot%40ProVersion/COURSE.md) · [数据表说明](./Apps%20Script/MaoBot%40ProVersion/DB/COURSE.md)

------------

## 📚 文档

- 🚀 [部署教程（图文）](./Apps%20Script/MaoBot%40ProVersion/COURSE.md) —— 含第十课「受保护内容与 MTProto 通道」完整上手
- 📘 [源码解析](./Apps%20Script/MaoBot%40ProVersion/README.md) —— 架构、模块清单、修正的问题清单
- 🖼️ [功能概览（长图）](./Apps%20Script/MaoBot%40ProVersion/%E5%8A%9F%E8%83%BD%E6%A6%82%E8%A7%88.md)
- 📝 [更新日志](./Apps%20Script/MaoBot%40ProVersion/CHANGELOG.md)
- 🤝 [贡献指南](./CONTRIBUTING.md) · [开源许可 MIT](./LICENSE) · [资源更新日志](./UPDATELOG.md)

------------

## 📦 版本状态

| 版本 | 状态 |
|:-----|:-----|
| 🌟 **MaoBot@ProVersion** | ✅ **推荐 · 持续更新 · 稳定维护**（本仓库唯一活跃版本） |
| MaoBot@OfficialVersion（V1.74） | ⛔ 已停止维护，历史存档，仅供回滚参考 |
| MaoBot@BetaVersion（一体化部署） | ⛔ 已停止维护，历史存档 |

仓库内同时保留上述历史目录以便对照与回滚；**新部署请一律使用 ProVersion**。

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
