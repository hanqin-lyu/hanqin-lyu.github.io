# 写作与发布

> 写 write-up 时只读这个文件。视觉规范（颜色、字体、组件、token）在根目录 `design.md`，改样式时才需要读。

## 内容基础

- **语气：** 第一人称 “I”，果断、架构师口吻：先说系统做什么、再给证据（“I engineer cloud security as one system”）。不用 “moving deeper”“spent time”“Covers” 这类松散措辞，不自夸，不用 “passionate”“rockstar”。
- **用结果说话：** 写可验证的结果——“the same code that deployed under Audit was rejected with a 403 under Deny”。规划中的项目用现在时描述设计，但状态 pill 必须如实（`PLANNED` / `IN PROGRESS`）。
- **Hero 讲行动、留悬念，不喊口号：** 首页 hero 用一两句写我做了什么（“I build Azure environments and then try to break into them…”），再用一句 hook 抛出问题（“Each time, the same question: would anything notice?”）。不要在 hero 里放架构总览或 badge 墙。
- **只写有出处的事实：** 卡片、时间线、briefing 里的每个数字和名词都要能在项目原文或计划文件里找到；没有依据就不写，规划中的项目只写计划里已定的东西。
- **命名：** 项目区叫 **Architecture**，lab 笔记叫 **Write-ups**（避免 “projects / labs” 的歧义）；三条方向是 “IAM”、“Cloud and AI”、“Blue team / SOC”。
- **英文变体：澳洲英语（`lang="en-AU"`）**，遵循 Australian Government Style Manual：
  - 拼写：colour、defence、organise、licence（名词）、centre、analyse。
  - 大小写：所有标题（页面 `<title>`、h1–h3、项目名、eyebrow、卡片标题）用句首大写（sentence case），冒号后也小写（“Module 2: the closed loop”）；产品与功能的官方名称保留大写（Microsoft Sentinel、Conditional Access、Azure Policy、Key Vault、Defender for Endpoint）；Microsoft 文档里小写的功能名照小写（workload identity federation、entitlement management、lifecycle workflows、advanced hunting、managed identity）。按钮与链接同样句首大写（“View projects”“Download resume (PDF)”）。eyebrow、status pill、表头在页面上由 CSS 显示为全大写，源文本仍写句首大写。
  - 数字：2 及以上用阿拉伯数字（“3 pre-deployment gates”“10 Logic Apps playbooks”“4-stage intrusion”），句首改写语序避免以数字开头；0 和 1 用单词（“each identity does one job”）。
  - 正文与标题里用 “and”，不用 “&”（专名如 MITRE ATT&CK 除外）。
  - 不用牛津逗号（“contained, hardened and delivered”），除非为避免歧义（“detection and response, and incident investigation”）。
  - 缩写 “vs”、“eg”、“ie” 不加句点。
- **状态词：** status pill 只放一个大写单词，表达“这个项目对安全做了什么”：`GOVERNED`、`ENFORCED`、`AUTOMATED`；未完成用 `PLANNED` 或 `IN PROGRESS`（不用 “Loading...”，后者像加载占位）。
- **认证名照官方写法：** `CompTIA Security+`、`SC-200`、Certificate IV in Cyber Security；进行中写作 `SC-100 – in progress`。
- **标点：** 补充说明用两侧带空格的 en dash（ – ），不用 em dash（—）；链接末尾用 “→”（“View details →”）；页脚写作 “© 2026 Hanqin Lyu · GitHub · LinkedIn · Email”，用 “·” 分隔；省略号用单字符 “…”。
- **不用 emoji。** 唯一的字形是 badge 前的 `✓`（已验证）与 `○`（进行中）。

## 如何添加一篇 lab 笔记

1. 只发布已退役或平台允许公开 write-up 的 lab。
2. 在 `data/labs.json` 的 `labs` 里加一项：`date`（ISO，如 `2026-12-01`）、`title`、`short`（首页列表用，“名称 – 主题”）、`subtitle`、`platform`、`difficulty`、`category`（必须是 `categories` 里的一个名字）、`track`、`attack`（ATT&CK ID 列表，首个显示在首页）、`tools`（首个显示在首页）、`href`（`Labs/xxx.html`）。
3. 复制 `Labs/poisonedcredentials.html` 为新页面：`<body class="write-up">`，保留空的 `<!-- build:nav --><!-- /build:nav -->`，改 `<title>`、description、hero（eyebrow “Write-up / 类别”、`h1.trim.trim-on-load`、导语、badge 行、meta 行）。正文有四个 section，它是调查报告，不是技术博客。先按笔记模板（`cyberdef/lab-note-template.md`）在本地写完整笔记，再把它压进下面的结构：
   - **Summary**（`#summary`）：一句结论、`fact-list` 要点（来源、证据、影响、ATT&CK，需要时加一行 Handling：怎么安全地处理样本、哪些内容已打码）、**Starting hypothesis** 表（阶段 / 预期 / 实际发现，标出落空的那一项）、`#timeline` 时间线（`FlagTimeline`，每行一个或几个 Flag 链接）、**Pivot chain** 表（手里的线索 / 拿去哪里查 / 换来什么）、IOC 表。没有时间戳的 lab（威胁情报、钓鱼工具包）时间列写 “Stage 1…” 或 VirusTotal 上的日期，时间线上方的说明写清楚是哪一种；pcap 可以用帧号。
   - **Analysis**（`#analysis`）：开头一句原理，然后每个 Flag 一个 `article.flag-step#flag-N`：问题、一条过滤器、发现，末尾 “↑ Timeline”。截图放在对应的 Flag 里（`evidence`，图放 `Labs/images/<lab>/`，压成 JPEG）。发布前逐张看截图：密码、token、平台题目里的答案提示（哪怕带星号）一律涂黑；第三方的样本下载链接裁掉。
   - **Response and hardening**（`#response`）：Respond 列表、一条 Sentinel 查询（注明未在本 lab 运行时照写）、Harden 表，最后一列写 “在第几个 Flag 打断攻击链”。
   - **Method review**（`#method`）：**Where to look** 表（想知道什么 / 去哪看 / 关键字段）、**Where I got stuck**（卡在哪个 Flag、为什么、怎么解决）、**Hypothesis check**（证实 / 落空 / 没想到）、最后一个 `note-box` 写一条能带到下一个 lab 的结论。只写这次真实发生的，没卡住就不编。
   保留平台原题链接（和用到的厂商报告链接）放在 Method review 末尾的 `related-box`。不写 Background、单独的 MITRE 表；ATT&CK 列在 Summary 的 fact-list 里。
4. 把这篇里作为独立步骤用到的命令加进 `data/tools.json`（同一次提交）：每行 `slug`（发布后不再改）、`cmd`、`purpose`、`used_in`（页面名）；并在 write-up 对应步骤处加 `<span class="use-anchor" id="use-<tool>-<slug>"></span>`。只写真的用过、写进了 write-up 的命令。
5. 运行 `python3 build.py`：首页 “Latest write-ups”、Write-ups 页统计、表格与 Tools 一起更新；有 Used-in 链接找不到锚点时直接报错。
6. 运行 `python3 build.py --check`，应输出 “All pages up to date.”。

## 发布前检查（所有页面）

1. **打码**：租户 ID、订阅 ID、对象 ID、公网 IP、真实邮箱和用户名，在正文、代码块和每一张截图里都遮掉；实验里虚构的公司名、人名和域名可以照常显示。write-up 另按上面的截图规则处理题目答案提示和样本链接。
2. **出处**：每个数字、时间、名词都能在项目 repo、lab 原文或简报原稿里找到。
3. **文案**：对照“内容基础”：澳洲英语、sentence case（冒号后小写，简报正文也一样）、两侧带空格的 en dash、不以数字开头、不用牛津逗号、不用 emoji。
4. **生成**：`python3 build.py` 后 `python3 build.py --check` 输出 “All pages up to date.”。GitHub Action `.github/workflows/build-check.yml` 在每个 PR 和推送到 `main` 时再跑一次 `--check`，漏跑 build 时会显示失败。
5. **预览**：用 `.claude/launch.json` 的 `site` 配置起本地服务（127.0.0.1:8765，不缓存），看新页面的亮色和暗色主题、手机宽度、侧边目录、页面内跳转和站内链接。
6. **提交**：一篇内容一次提交，提交信息写 “<区域>: <做了什么>”，例如 “Write-ups: add Reveal…”、“Briefings: …”。
