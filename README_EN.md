<p align="right">
  <a href="./README.md">中文</a> · <b>English</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/TgBot%40XiaoMao-ProVersion-blue?style=for-the-badge" alt="version" />
  <img src="https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge" alt="free" />
  <img src="https://img.shields.io/badge/Google%20Apps%20Script-Platform-orange?style=for-the-badge" alt="platform" />
  <img src="https://img.shields.io/badge/Smoke%20tests-634%20passed-success?style=for-the-badge" alt="tests" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="license" />
</p>

<h1 align="center">🤖 TgBot@XiaoMao</h1>

<p align="center">
<b>A free, stable, continuously maintained Telegram bot</b><br />
Powered by Google Apps Script · Group moderation / AI / channels / protected-content downloads in one<br />
<a href="https://github.com/xiaomaoJT/TgBot">github.com/xiaomaoJT/TgBot</a>
</p>

------------

## 🎯 Core Highlights

### 1️⃣ Free and ready out of the box
No server needed — it runs on the **GAS free tier**. Three setup steps and it creates tables, registers the command menu and binds the Webhook for you. The classic Webhook 302 issue is fixed, and `bash Tools/push.sh` hot-updates your code in one line. **Actively maintained.**

### 2️⃣ One bot, both group moderator and AI assistant
The full moderation kit: DFA-based profanity filtering, anti-spam, join verification, cumulative warnings with auto-removal, and permission control. Plus **12 free LLM providers** with automatic failover and quota protection — chat, summaries, coding, rewriting, image understanding and group digests. Weather, trending topics, redeem codes, image generation and translation live in the same bot too.

### 3️⃣ Channel subscriptions with keyword auto-forwarding
Subscribe to public channels and search their history. Rules match on **channel × keyword × target chat** and forward hits to your group (up to 5 targets per post). Rich messages render real tables, while query results use **ephemeral messages** — only the asker can see them, so groups stay clean.

### 4️⃣ Download protected videos from a link
Bot API can't do this, so this bot does it over MTProto: send a channel post link, a local worker reads and downloads the media, then sends it back as a **brand-new message** you can long-press and save in Telegram. Only for content you already have the right to access — personal archiving, no redistribution.

> **Under the hood**: 15 modules · ~14,263 lines · 634 smoke tests passing · 590 top-level declarations with zero duplicates. 18 real bug fixes, i18n, externalized secrets, Webhook self-healing and a declarative command registry — see the [source walkthrough](./Apps%20Script/MaoBot%40ProVersion/README.md) (Chinese).

------------

## 🧩 What It Can Do

| Category | What you get | Sample commands |
|:---------|:-------------|:----------------|
| Search / Utility | Weather, trending topics, redeem codes, IP/phone lookup, translation, short links, QR codes, calculator, image generation | `/weather` `/hot` `/app` `/free` `/tr` `/calc` `/img` |
| AI | Multi-model chat, summaries, Q&A, coding, rewriting, image understanding, group digests, to-do extraction | `/ai` `/sum` `/ask` `/code` `/see` `/digest` `/models` |
| Channels | Subscribe, search history, keyword-triggered forwarding | `/ch add` `/ch log` `/ch key` |
| Moderation | Ban / kick / mute / warn / pin / bulk delete / permissions / owner proxy messages | `/manage` `/ban` `/warn` `/purge` `/auth` `/say` |
| Protected content | Link diagnosis → MTProto download → re-send as a savable message | `/probe` `/probe mt --send` `/mtkey` `/session` |
| Maintenance | Health checks, hot updates, secret management, diagnostics | `/health` `/push` `/reload` `/webhook` `/mode` |

------------

## 🚀 Get Started in 3 Steps

```text
1. Copy all .gs files under Modules/ plus appsscript.json into your GAS project
2. Set EXECID / BOTID / KingId / botIdAlone in Modules/Secrets.gs
   (secrets are gitignored; after cloning: cp Modules/Secrets.gs.example Modules/Secrets.gs)
3. Run initDatabase() then onBotInit()
```

`onBotInit()` automatically creates tables → runs self-checks → registers the command menu → installs the scheduler → binds the Webhook.

👉 [Illustrated deployment guide (Chinese)](./Apps%20Script/MaoBot%40ProVersion/COURSE.md) · [Database schema (Chinese)](./Apps%20Script/MaoBot%40ProVersion/DB/COURSE.md)

------------

## 📚 Documentation

- 🚀 [Deployment guide (Chinese)](./Apps%20Script/MaoBot%40ProVersion/COURSE.md) — includes Lesson 10: "Protected Content & the MTProto Channel"
- 📘 [Source walkthrough (Chinese)](./Apps%20Script/MaoBot%40ProVersion/README.md) — architecture, module list and bug-fix details
- 🖼️ [Feature overview infographic](./Apps%20Script/MaoBot%40ProVersion/%E5%8A%9F%E8%83%BD%E6%A6%82%E8%A7%88.md)
- 📝 [Changelog](./Apps%20Script/MaoBot%40ProVersion/CHANGELOG.md)
- 🤝 [Contributing](./CONTRIBUTING.md) · [MIT License](./LICENSE) · [Release notes](./UPDATELOG.md)

------------

## 📦 Version Status

| Version | Status |
|:--------|:-------|
| 🌟 **MaoBot@ProVersion** | ✅ **Recommended · Actively developed · Stable** (the only maintained version) |
| MaoBot@OfficialVersion (V1.74) | ⛔ No longer maintained — historical archive for rollbacks only |
| MaoBot@BetaVersion (all-in-one) | ⛔ No longer maintained — historical archive |

Older directories are kept for comparison and rollback only. **All new deployments should use ProVersion.**

------------

## 🎟 XiaoMao Channel · Group

<div align="center">
<a href="https://t.me/ListenToMao" target="_blank">
<img src="https://img.shields.io/badge/Telegram-XiaoMao%20Channel-blue" alt="channel" style="margin-bottom: 5px;" />
</a>
<a href="https://t.me/hSuMjrQppKE5MWU9" target="_blank">
<img src="https://img.shields.io/badge/Telegram-XiaoMao%20Group-red" alt="group" style="margin-bottom: 5px;" />
</a>
<a href="https://t.me/Xiao_MaoMao_bot" target="_blank">
<img src="https://img.shields.io/badge/Robot-XiaoMaoBot-orange" alt="bot" style="margin-bottom: 5px;" />
</a>
</div>

------------

## 📄 License

Released under the **MIT License** — see [LICENSE](./LICENSE).

In short: you may **use, copy, modify, merge, publish, distribute, sublicense and sell** it, including commercially. The only requirement is to **retain the copyright and license notices**. The software is provided "as is", **without any warranty**.

> Note: MIT allows others to use this project (including modified versions) commercially. If you want to restrict commercial use, switch to a different license (e.g. AGPL-3.0); the author does not impose such a restriction.

## 🎟️ Disclaimer

- **Learning and research**: this project is a practice exercise in Telegram Bot and Google Apps Script development. The author makes no guarantee of legality, accuracy or effectiveness; judge applicability under your local laws.
- **Compliance is your responsibility**: do not use this project for unlawful purposes. You are responsible for all content and consequences arising from a bot you deploy.
- **Third-party services**: this project depends on Telegram Bot API, Google Apps Script and several public endpoints. Their availability, quotas and terms are determined by their providers; the author is not liable for outages, bans or data loss caused by them.
- **Credential safety**: Bot Token, spreadsheet ID and Webhook URL are held and managed solely by the deployer, who bears the consequences of any leakage.
- **Privacy**: this project does not actively collect user data; `/calc` and AI commands send necessary content to the corresponding third-party endpoints — assess this before use.
- **No warranty**: the software is provided "as is", and the author is not liable for any direct or indirect loss arising from its use or inability to use it.
- **Rights notices**: if any person or organization believes this project infringes their rights, please provide identity and ownership proof; the author will remove the relevant content after verification.

<p align="center">
⚠️ Please credit the source when referencing this project · <b>@XiaoMao</b>
</p>
