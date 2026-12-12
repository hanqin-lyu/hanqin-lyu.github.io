# Hanqin Lyu Portfolio — Design System

> 来源：`style.css` 与 `index.html`（commit 4126921）。标注【补充】的是本次新增，尚未写回 `style.css`。
> 在线版：https://claude.ai/artifact/AWec8LgHLRaH6bgH1kTsS7

一套为“云安全工程师作品集”而生的克制、证据导向的视觉语言：低眩光的冷灰底、Azure 蓝作为唯一品牌色（三条项目方向另有各自的识别色）、绿色只代表“已验证”，标题用 Space Grotesk，正文用 IBM Plex Sans，所有“机器味”的元数据（认证、标签、状态）用 IBM Plex Mono。

## 设计原则

1. **证据先于修饰。** 页面像一份审计报告：状态、指标、截图、决策记录。不用插画、渐变、阴影来制造氛围。
2. **一种品牌色。** `azure` 承担链接、主按钮、眉标、数字；其它颜色都只是信号（`verified` = 已完成，`warn` = 进行中）。唯一的例外是 Architecture 的三条方向色（`track-iam` 橙、`track-cloud` 绿、`track-soc` 蓝），只用来标出一个项目属于哪条方向：卡片上的圆点、侧栏选项、面板描边与底色、卡片 hover 描边与 trim。不要拿方向色做按钮、链接或状态。第二个例外是 Write-ups 的四个类别色（`cat-network` 灰蓝、`cat-endpoint` 灰紫、`cat-intel` 灰青、`cat-cloud` 玫瑰灰），低饱和，只用来标出一篇 write-up 属于哪个类别：类别圆点、表格行左侧 3px 边条、选中的筛选标签。不整行涂色。
3. **Mono 即元数据。** 凡是“可被机器核对”的信息——认证名、技术栈、状态、表头、meta——都用 `mono` 族。人写的叙述用 `body` 族。
4. **描边为主，阴影只为交互。** 层级靠 `line` 1px 描边与 `surface` / `bg` 的明度差建立；唯一的阴影 `shadow-raised` 只在项目卡片被悬停或聚焦时出现，没有任何元素常驻阴影。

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

## 颜色

- 页面底色 `bg`；所有“卡片”类容器（导航、项目卡、KPI、图表框、callout）用 `surface` 加 `line` 描边。
- 正文 `ink`；导语、描述、表格单元格 `ink-soft`；tag、meta、图注、页脚、表头 `ink-faint`。三档文字都只读在 `bg` / `surface` / `surface-tint` 上。
- 链接与主操作用 `azure`，hover 用 `azure-bright`；主按钮文字用 `on-azure`（不要写死 `#fff`，dark 主题会失效）。
- `verified` + `verified-tint` + `verified-line` 只用于“已完成/已认证”；`warn` + `warn-tint` + `warn-line` 只用于“进行中”。两者都必须同时有文字或字形（✓ / ○ / 单词），不能只靠色相区分。
- `surface-tint` + `azure-line` 是“相关/延伸阅读”的底，例如 `related-box` 与 azure badge。
- **方向色：** `track-iam`（橙）/ `track-cloud`（绿）/ `track-soc`（蓝）各配一个 `-tint` 底，只出现在带 `data-track` 的元素上，CSS 把它们映射为局部变量 `--track` / `--track-tint`。`track-iam` 与 `warn` 色相接近，但方向色只用于圆点和描边、`warn` 只用于进行中胶囊，两者不会出现在同一个位置。
- **类别色：** `cat-network` / `cat-endpoint` / `cat-intel` / `cat-cloud`（玫瑰灰，Cloud forensics）各配一个 `-tint` 底，只出现在带 `data-cat` 的元素上，映射为局部变量 `--cat` / `--cat-tint`。比方向色更灰，因为它们在一张表里成排出现；文字对 `surface` 与各自 tint 都 ≥4.5:1。新增类别时先在 `data/labs.json` 的 `categories` 里登记，再加一对 token。
- **Light 主题为长时间阅读调校：** 底色 `bg` 用低眩光冷灰 `#eef0f3`（不是近白），卡片 `surface` 用灰白 `#f8f9fa`（不是纯白），正文 `ink` 用 `#1b2230`（不是纯近黑）。最大文字对比约 15:1，所有文字组合仍达 WCAG AA。不要把 `surface` 改回 `#ffffff`，也不要引入暖米色，保持冷灰的技术调性。
- **Dark 主题：** 所有颜色 token 都有 dark 值。azure 在 dark 中提亮到 `#5aa9e6`，所以主按钮文字随 `on-azure` 变为深色。
- **文字选中：** `::selection` 用 `azure-line` 底、`ink` 字。

## 字体

- 三个 Google Fonts 托管字体，`display` = Space Grotesk 500/600/700，`body` = IBM Plex Sans 400/500/600，`mono` = IBM Plex Mono 400/500/600，一次性用一条 `fonts.googleapis.com` 链接加载（见 `components/bundle.css` 顶部）。
- 层级：`display-hero`（44px，移动端 `display-hero-mobile` 32px）→ `heading-section` 26px → `heading-card` 19px。标题行高统一 1.15，正文 1.6。
- 正文 16px `body`；卡片内 15px `body-card`；表格与 callout 14.5px `body-small`；按钮与 “View details →” 用 `ui-strong`。
- Mono 字号很小（11–14px），靠字距撑开：`eyebrow` 0.08em、`pill` 0.06em、`table-head` 0.05em。不要把 mono 用于超过一行的段落。
- 不要引入第四种字体，也不要用 Inter / Roboto 替代。

## 间距与布局

- 内容居中，`.wrap` 最大 `wrap-max`（920px），左右 gutter `space-24`。单列阅读体验；首页 3 张方向简卡用三列网格（`card-grid.cols-3`，间距 `space-20`，≤760px 变一列），Architecture 页面板里的卡片是单列。
- 纵向节奏：section 上下 `space-64`（移动端 `space-48`），hero 顶部 `space-96`；section 之间用 `line` 分隔线，最后一个 section 无分隔线。
- 间距 token 以像素命名（`space-4` = 4px），源站使用的半步（6/10/14/18）都保留，不要四舍五入到 8px 网格。
- 唯一断点 `breakpoint-sm`（640px）。导航 sticky，高 `nav-height`，锚点用 `scroll-offset`（88px）避让。≤640px 时导航变两行：上行文字标 + 主题切换按钮，下行链接；锚点避让 116px。
- 行宽：导语 `measure-lede`（56ch），section 说明 `measure-section`（60ch），首页 h1 `measure-title`（15ch）。

## 描边、圆角、阴影

- 所有容器圆角 `radius`（10px）；tag 用 `radius-sm`（6px）；badge 与 pill 用 `radius-pill`。
- 描边统一 `border-hairline`（1px）。唯一的粗边是 `note-box` 左侧 `border-accent`（3px `azure`），只用于“方法/限制说明”，不要推广到其它卡片。
- 阴影只有一个：`shadow-raised`，三层叠加（1px 贴边影 + 4px 柔影 + 16px 带一点 azure 的弥散影；dark 主题换为更深的黑色），只用于项目卡片 hover / focus-visible，配合 `border-color: azure` + `translateY(-2px)`。不要给静态容器、按钮或 callout 加阴影。

## 交互状态

- **Hover：** 链接 `azure` → `azure-bright` 并加下划线；导航链接只变色不加下划线；项目卡片描边变 `azure`、上移 2px 并浮起 `shadow-raised`；次按钮描边与文字变 `azure`。
- **Focus：** 所有可聚焦元素 `focus-ring`（2px）实线 `azure-bright` 外框，offset 2px；在 `bg`、`surface` 上均 ≥3:1。键盘聚焦项目卡片时同样浮起阴影。
- **动效：** 0.2s ease 的描边/位移过渡、平滑滚动，以及下面的 trim 动画；`prefers-reduced-motion: reduce` 时全部关闭。
- **呼吸灯：** 慢呼吸 `breathe`（3.6s，透明度 1 → 0.45、缩放 1 → 0.8）表示“在线 / 已验证”，用在首页卡片的方向圆点、首页 “Latest write-ups” 与 Write-ups 表格每行的分类圆点（按分类色呼吸；筛选标签上的圆点是控件，不呼吸）、证书 ✓。同一组里相邻元素错开 `animation-delay`，不同步闪。不要再推广到其它元素，否则就不再是“状态”了。

## Trim

Trim 是本系统唯一的“强调动效”，灵感来自柜门上的两根拉手：标题下方一对 2px × 18px 的 `azure` 短条，中间一道 2px 门缝。播放时两段从门缝向两侧画出（`scaleX`），再各向外分开 6px（门缝变 14px），像柜门被打开，停留后淡出。缓动 `cubic-bezier(0.22, 1, 0.36, 1)`。它表示“这里被打开了 / 你到了这里”。

| 位置 | 触发 | 时长 |
|---|---|---|
| section 标题下方 6px（`.section:target .section-head h2`：About） | 站内锚点跳转 | 延迟 0.35s，2s 内画出、打开、停留、淡出 |
| badge 行下方 14px（`.badge-row[id]:target`） | 站内锚点跳转 | 同上（样式保留；拆页后首页 badge 行已不再是锚点） |
| 项目卡片标题下方（`h3.trim.trim-play`，首页与 Architecture 页；带 `data-track` 时短条用方向色） | 点击卡片 | 1.2s；画出并打开后约 0.6s 跳转到项目页 |
| 项目页与 lab 笔记 hero 标题下方 8px（`h1.trim.trim-on-load`） | 页面加载 | **反向（关闭）**：延迟 0.35s，1.8s 内以打开状态淡入、合拢到 2px 门缝、停留、收回门缝消失；只播一次 |

开门与关门是一来一回：在首页点卡片是“打开柜门”，进入项目页是“门在身后关上”。不要让项目页标题也播放打开动画。

另有 hero eyebrow 前 18px 短横线的开场画出（0.2s 延迟、0.9s），是同一母题的单线版本。

- 静止时不可见，绝对定位，不改变排版；section 标题与说明之间为此留 `space-14`。
- 重复点击同一锚点：`site.js` 切换 `.trim-replay`，换用内容相同的 `*-replay` 关键帧来重播。
- 点击卡片的延迟只对普通左键生效；Cmd / Ctrl / Shift 点击与 `prefers-reduced-motion` 直接跳转，不播放。浏览器“返回”时 `pageshow` 复位卡片。
- 只给“刚被到达或打开”的标题用：不常驻、不换色、不加粗，一屏同时最多一对在动。

## 主题切换

- 每个页面导航最右侧有一个主题切换按钮（`ThemeToggle`）：32px 圆形、`line-strong` 描边、`surface` 底、`ink-soft` 图标，hover 时图标与描边变 `azure`。
- light 显示月亮（点击进入 dark），dark 显示太阳（点击回到 light）；两个 16px 线性图标旋转 90° 并缩放交叉淡入，0.5s。
- 访客未选择时跟随系统 `prefers-color-scheme`；点击后在 `<html>` 上写 `data-theme` 并存入 `localStorage`（键 `theme`），刷新与跨页面保持。
- 每页 `<head>` 在样式表之前有一行内联脚本，首帧前套用已保存的主题，避免闪烁；交互逻辑在根目录 `theme.js`。
- 切换时 `theme.js` 给 `<html>` 加约 0.45s 的 `.theme-switching`，让背景、文字、描边 0.35s 交叉过渡；`prefers-reduced-motion` 下直接切换。
- 按钮的 `aria-label` / `title` 随状态变为 “Switch to dark mode / light mode”，`aria-pressed` 表示是否为 dark。
- Mermaid 图的配色固定为浅色，所以 `diagram-block` 在两个主题下都保持浅色底（`diagram-surface`）。

## 站点结构与生成

站点拆成 5 类页面，各有自己的导航项；首页只做“橱窗”，高度不随内容增长。

| 页面 | 内容 | 增长方式 |
|---|---|---|
| `index.html` | hero（行动 + 悬念）、“What happened” 3 张简卡（每条方向一张，3 列）、最新 3 篇 write-up、“Latest briefing” 单卡（`#briefing`）、About（两段 + 两个证明链接） | 固定：只显示 `featured` 项目与最新 3 篇 write-up |
| `projects.html`（Architecture） | 侧栏三条方向（IAM / Cloud and AI / Blue team / SOC），悬停或点击切换右侧面板 | 加项目 = 在对应方向加卡片 |
| `labs.html`（Write-ups） | 3 个统计数字 + 类别筛选标签 + write-up 表格（按类别分组，组内最新在前；不显示日期）+ Tools 手风琴 | 加 write-up = 加一行；它用到的命令加进 `data/tools.json` |
| `certifications.html` | 按组列出全部认证，状态、签发方、日期、Verify 链接 | 加认证 = 加一行 |
| `Projects/*.html`、`Labs/*.html` | 详情页与 lab 笔记 | 每篇一页 |
| `Briefings/*.html` | 威胁态势简报（暂无导航项；入口是首页卡片和相关 write-up 页脚） | 每篇一页，见“威胁态势简报” |

- **数据：** `data/projects.json`、`data/labs.json`、`data/tools.json`、`data/certifications.json`。未知值写字面量 `"TODO"`，页面上显示为 “date TODO” 等可见占位；没有 URL 时不出 “Verify →”，不留死链。
- **生成：** 根目录 `build.py`（仅标准库）只替换页面里 `<!-- build:名字 -->…<!-- /build:名字 -->` 之间的区域，其余仍是手写 HTML。区域：`nav`（每页）、`featured`、`latest-labs`、`project-total`（首页）、`project-tracks`、`project-split`（Architecture）、`lab-stats`、`lab-filters`、`lab-rows`、`lab-tools`（Write-ups）、`cert-groups`（Certifications）。方向在 `data/projects.json` 的 `tracks` 里定义，每个项目用 `track` 字段归属；规划中且还没有设计页的项目不写 `href`，生成一张不可点击的卡片。`data/labs.json` 只列已发布的 write-up；`categories` 定义筛选顺序与颜色键，每篇的 `category` 必须在其中，否则 `build.py` 报错。生成后的 HTML 直接提交，GitHub Pages 没有构建步骤。`build.py` 同时给所有页面里本地 CSS / JS 的链接（`style.css`、`briefing.css`、`theme.js`、`site.js`、`toc.js`、`briefing.js`）加上 `?v=<文件内容 SHA-256 前 8 位>`：GitHub Pages 让浏览器把 CSS / JS 缓存 10 分钟，版本号一变浏览器就立刻取新文件，部署后不会出现“新 HTML 配旧样式”。所以改了这些文件也要运行一次 `python3 build.py`，否则 `--check` 会报页面过期。新增本地 CSS / JS 文件时把它加进 `build.py` 的 `ASSETS`。它还给每个本地 `<img>` 写上文件实际的 `width` / `height`（从 PNG / JPEG 文件头读取）：浏览器先留好位置，懒加载的截图不会在跳到 `#flag-N` / `#use-…` 之后把目标挤下去；CSS 仍用 `height: auto` 缩放。图片路径不存在时报错。
- `build.py` 处理根目录、`Projects/`、`Labs/`、`Briefings/` 下的页面；新建页面目录时要加进 `pages()`。
- `python3 build.py` 重写页面；`python3 build.py --check` 不改文件，有页面过期时退出码为 1。
- **脚本：** `theme.js`（主题，每页）、`site.js`（trim 重播、卡片点击 trim、Architecture 方向切换、Write-ups 类别筛选与 Tools 手风琴；首页与列表页）、`briefing.js`（项目页简报）、`toc.js`（项目页与 write-up 的侧边章节导航）。

### 如何添加一篇 lab 笔记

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

### 如何添加或更新一个 Architecture 项目

项目页的事实只来自项目自己的 repo（README、plan、`docs/`、证据文件）；repo 里找不到出处的数字和说法不写。

**规划阶段（还没做完）**
1. 在 `data/projects.json` 的 `projects` 里加一项：`layer`（`layers` 里的编号）、`track`（`iam` / `cloud` / `soc`）、`status` 写 `PLANNED`、`planned: true`、`featured: false`、`briefing: false`、`title`（句首大写）、`teaser`（首页简卡用，一句）、`summary`（Architecture 卡片用，一两句）、`tags`（3–4 个官方产品名）。还没有设计页时不写 `href`，生成一张不可点击的卡片。
2. 有了设计页再加 `href`。设计页放 `Projects/<Kebab-Case-Name>.html`（新文件名不带空格），hero：eyebrow “Planned project / <方向长名>”、`draft-tag`（“Draft scope · Mon YYYY”）、`h1.trim.trim-on-load` 与 `title` 一致、一段导语讲要回答的问题、`badge-row`、`meta-row`（“Planning · GitHub repository”）。正文按“问题 → 怎么做 → 设计取舍”组织，至少有 **Design decisions**；只写计划里已经定下的东西。
3. 卡片按钮自动显示 “Read the design →”。

**完成阶段**
1. 改 `data/projects.json` 这一项：`status` 换成一个说明“对安全做了什么”的大写词（`GOVERNED`、`ENFORCED`、`AUTOMATED`、`INVESTIGATED`…），`planned: false`，`briefing: true`，确认 `href`。`featured` 每条方向只留一个已完成项目（首页 “What happened” 3 张卡，一条方向一张）；新项目要上首页，就把同方向旧项目的 `featured` 改成 `false`。
2. 页面 hero：eyebrow “Project / <主题>”、`h1` 与 `title` 一致、一句导语讲系统做什么、`badge-row` 放技术栈、`meta-row` 写 “<对应认证> aligned · Updated Mon YYYY · GitHub repository”。每次实质更新都改 “Updated”。
3. hero 之后是 `#briefing` 60 秒简报（六张固定结构，见下一节），然后是技术正文。每个 `##` 一个 `section.section`，带 `id` 和 `data-toc`（`toc.js` 生成侧边目录）。正文按项目类型二选一：
   - **搭建类**（身份、guardrail、闭环 SOC）：`Module N: <名字> – <这块证明了什么>` 若干节，接 **Questions and answers**、**Known gaps**。
   - **响应类**（入侵响应、BEC）：**The intrusion**（或 The incident）、**Detections**、**Investigation**、**Response and prevention**、**Ticket and report**、**Design decisions**、**Known gaps**。
   两类都必须有 **Known gaps**：写清没做到什么、为什么，不删没过的结果。
4. 架构和流程图用 Mermaid（`diagram-block`）；截图放进对应模块的 `evidence`，图放 `Projects/images/<项目>/`，压成 JPEG、长边 ≤ 1600px。
5. 运行 `python3 build.py`，再按“发布前检查”走一遍。

### 发布前检查（所有页面）

1. **打码**：租户 ID、订阅 ID、对象 ID、公网 IP、真实邮箱和用户名，在正文、代码块和每一张截图里都遮掉；实验里虚构的公司名、人名和域名可以照常显示。write-up 另按上面的截图规则处理题目答案提示和样本链接。
2. **出处**：每个数字、时间、名词都能在项目 repo、lab 原文或简报原稿里找到。
3. **文案**：对照“内容基础”：澳洲英语、sentence case（冒号后小写，简报正文也一样）、两侧带空格的 en dash、不以数字开头、不用牛津逗号、不用 emoji。
4. **生成**：`python3 build.py` 后 `python3 build.py --check` 输出 “All pages up to date.”。GitHub Action `.github/workflows/build-check.yml` 在每个 PR 和推送到 `main` 时再跑一次 `--check`，漏跑 build 时会显示失败。
5. **预览**：用 `.claude/launch.json` 的 `site` 配置起本地服务（127.0.0.1:8765，不缓存），看新页面的亮色和暗色主题、手机宽度、侧边目录、页面内跳转和站内链接。
6. **提交**：一篇内容一次提交，提交信息写 “<区域>: <做了什么>”，例如 “Write-ups: add Reveal…”、“Briefings: …”。

### 更新简历

简历 PDF 放在根目录，文件名固定为 `Hanqin_Lyu_Cloud_Security_Engineer_Resume.pdf`（`build.py` 里的 `RESUME`，所有 “Download resume (PDF)” 链接都指向它）。换新版时直接覆盖同名文件，不改名；文件名要改就同时改 `RESUME` 并运行 `build.py`。

## Briefing（60 秒简报）

给 HR、非技术 Hiring Manager 看的可翻页简报，放在每个已完成项目页的 hero 之后、技术正文之前（`<section id="briefing">`，标题 “60-second briefing”）。原来的 Overview 和 “What this project demonstrates” 与简报重复，已删除。技术长文照旧在下面，两类读者各取所需。代码在根目录 `briefing.css` / `briefing.js`，零依赖，样式全部走 tokens。

**六张固定结构**（`<article class="slide">`，每张一个 `slide-kicker` + `h3.slide-title.trim`）：

| # | Kicker | 内容 | 组件 |
|---|---|---|---|
| 1 | The problem | 一句业务语言的风险 + “I set out to answer: …” | `slide-body` |
| 2 | What I built | 三个零术语步骤，术语只放在小字里 | `slide-steps`（线性 SVG 图标 + `em` 技术标签） |
| 3 | How it works | 四个节点的流程，每按一次 Next 点亮一个 | `slide-flow`，`li[data-fragment]` |
| 4 | Proof | 一张**真实截图**（点击看原图，最高 360px 顶部裁切），没有截图就用前后对比表 | `slide-proof` / `metrics-table` |
| 5 | Results | 4 个可验证数字，每个配一句大白话 | `kpi-row` |
| 6 | What this shows | 三条可迁移能力 + “Read the full write-up ↓” / “Download resume (PDF)” | `slide-points` + `slide-actions` |

**文案规则：** 澳洲英语，完全遵循上面“内容基础”（sentence case、两侧带空格的 en dash、2 及以上用数字且不以数字开头、不用牛津逗号）；每张正文 ≤ 25 词左右；不出现未解释的缩写；只写原文里有依据的事实和数字；不用 AI 生成图片——证据用原文截图，说明用 tokens 绘制的线性 SVG。

**交互：**
- 翻页：Next / 上一张按钮、进度点、← → / PageUp / PageDown / Home / End、触屏左右滑；每翻一页标题下播放一次 trim。
- 自动播放**默认开启**：简报一半进入屏幕时开始，每张 6.5s、流程每步 2.2s，控制栏顶部有 `azure` 进度线；滚出屏幕或切走标签页时暂停、回来继续。读者手动操作、播完一遍、从深链打开、或开启 `prefers-reduced-motion` 时不自动播放；▶ / ⏸ 按钮或 P 键可随时切换。
- 深链：`#briefing-N` 打开第 N 张并滚到简报，翻页时地址栏同步（`replaceState`）。
- 全屏：固定覆盖层立即铺满窗口，并在支持时叠加原生全屏；Esc 或按钮退出。
- 无 JS / 打印：所有幻灯片竖排完整可读；手机（≤760px）上卡片高度跟随当前这一张。
- 读屏：`aria-roledescription="carousel"` / `"slide"`，`aria-live` 播报 “Slide 2 of 6”，非当前页 `inert`。

**入口：** Architecture 页已完成项目的卡片里有 “60-sec briefing →”（`card-briefing`，`ink-soft`），直达项目页 `#briefing`。首页简卡不放这个入口。

## 威胁态势简报（Briefings/）

和上面的 60 秒项目简报不是一回事：这里是独立页面，分析一段时间内的真实事件，并对照 ATT&CK、合规框架和我自己的 write-up。

- **快照：** 每篇有一个截止日期（eyebrow “Briefing / Threat landscape”，日期行 “Snapshot as of 11 Dec 2026”），发布后不再更新，也没有 “last updated” 或更新记录；之后的进展写成新的 follow-up 简报。
- **每句话都有着落：** 只写能在面试里讲清楚的内容。事实要有出处，判断写成我自己的看法；未经核实的说法（如攻击者在论坛上的叫卖）不写。Sources 只列正文引用过的链接，正文引用的外部链接也都要列进 Sources。没做过、也没计划做的实验不提，写清楚不在范围内即可。
- **结构：** 套用 write-up 页面（`body.write-up`、`toc.js` 侧边目录）：页头是 eyebrow + 短 h1（手机上不超过 3 行）+ `.lede` 副标题 + badge + 日期行；每个 `##` 一个 `section[data-toc]`，正文放 `.prose`，有表格时放进 `.table-scroll` + `.stack-table`。Sources 里的裸 URL 写成 `a.source-url`（可断行，不撑宽页面）。站内链接写相对路径。
- **入口：** 暂不加导航项。首页 `#briefing` 放最新一篇的单卡（`project-card simple-card`，不带 `data-track`，所以 `--track` 取 azure）；相关 write-up 在页脚加一行 “Seen in the wild: …”。

### 如何发布一篇简报

- **节奏**：每两周一篇。有大事就写近期事件，没有就回顾一起较早的事件。
- **原稿**：先写 Markdown 原稿，存为 `Briefings/src/<同名>.md`，和页面放在同一次提交里，“原文照录”才有据可查。
1. 新页面 `Briefings/<主题>-<年份>.html`（kebab-case），复制最近一篇简报。hero：eyebrow “Briefing / Threat landscape”、`h1`、一句导语、`badge-row` 放对照的框架（ATT&CK、合规框架）、`meta-row` 写 `<time datetime="YYYY-MM-DD">Snapshot as of D Mon YYYY</time>`。
2. 正文按原稿逐字转换（结构规则见上）。最后两节固定为 **What I haven't covered yet**（没覆盖的事件和原因）和 **Sources**（每条来源带链接和日期）。
3. 首页 `index.html` 的 `#briefing` 卡片**手动**换成新的一篇（不在 `build.py` 管理范围内）：`href`、`h3` 标题、一行 “<导语> · snapshot as of D Mon YYYY”。
4. 和简报里的模式相关的 write-up，页脚 “← Back to all write-ups” 下面加或替换 “Seen in the wild: <简报链接> (briefing)” 这一行；旧简报的反链换成新的，同一篇 write-up 页脚只留一行。
5. 运行 `python3 build.py`，再按“发布前检查”走一遍。

## 图像与图表

- 截图放在 `evidence` 中：满宽、`line` 描边、`radius` 圆角，下接 `diagram-caption`。上传前看一遍截图，确认只有实验数据；长边压到 1600px 以内。
- 架构与流程图用 Mermaid，放在 `diagram-block` 中（`surface` 底、`space-24` 内边距、可横向滚动）。
- 不使用装饰性照片、头像或插画。

## 图标

- 系统没有图标库，也没有 logo。品牌标识是纯文字标 **HanqinLyu**（`mark` 样式，`Lyu` 用 `azure`）。
- 仅有两个文字字形：`✓`（verified badge）与 `○`（pending badge），由 CSS `::before` 生成，不要手写进文本。
- 方向箭头 “→” 作为文字字符使用。
- 唯一的图形图标是主题切换按钮里的月亮与太阳：内联 SVG，24 网格、16px、`stroke: currentColor`、线宽 1.6、圆角端点，无填充。新增图标须沿用同样的线性规格，不要混用 emoji 或填充图标。

## 无障碍

- 主要文字对比度：`ink` ≥13.9:1，`ink-soft` ≥7:1，`ink-faint` ≥5:1（两个主题）。
- 已知差距：`line-strong` 作为次按钮、主题切换按钮与 pending badge 描边在 `surface` 上约 1.55:1，低于 3:1；这些控件靠文字或图标可识别，若要改进，可将描边换为 `ink-faint`。
- 状态永远同时有文字：不要只用绿/橙色点表示状态。

## 补充项（本次完善）

- 新增 `Briefings/` 威胁态势简报页、首页 “Latest briefing” 卡片（`.project-card:not([data-track])` 用 azure）和 5 篇被引用 write-up 的页脚反链；`.source-url` 让长链接断行。
- 新增 dark 主题，以及 `on-azure` 前景色 token。
- 把源站硬编码的颜色提升为 token：`azure-line`、`verified-line`、`warn`、`warn-tint`、`warn-line`、`warn-ink`、`warn-ink-strong`。
- 把项目页内联样式（`kpi`、`note-box`、`evidence`）收进组件。
- 形成完整的间距、圆角、布局 token，并加入 `prefers-reduced-motion` 处理。
- 状态词规范：用 `IN PROGRESS` 替代 “Loading...”。
- Trim 强调动效（柜门拉手式）：锚点跳转、项目页标题、点击卡片（见 Trim 一节）。
- 卡片悬停多层阴影 `shadow-raised`。
- 导航新增 About 锚点。
- Light 主题改为低眩光配色（冷灰底、灰白卡片、柔和正文色）。
- 主题切换按钮（月亮 / 太阳）与 `theme.js`；手机端导航改为两行。
- 文案改为果断的架构师口吻，并统一为澳洲英语（Australian Government Style Manual）：sentence case、spaced en dash、and 代替 &、2 以上用数字、`lang="en-AU"`。
- 60 秒简报 Briefing（`briefing.css` / `briefing.js`）：六张固定结构、默认自动播放、深链与全屏；首页卡片新增 “60-sec briefing →”。
- 拆分为多页（首页、Projects、Labs、Certifications、lab 笔记），`data/*.json` + `build.py` 生成共享导航与列表；新增组件 NavActive、NavCount、ButtonSmall、BadgeLink、CardGrid2、HeadRow、PageHero、FilterChip、LayerGroup、LabRow、StatRow、TableBox、CertRow、CodeBlock、Prose。
- 首页改为“橱窗”：hero 讲行动与悬念、3 张方向简卡、About 两段加证明链接。Projects 改名 Architecture，按三条方向（IAM / Cloud and AI / Blue team / SOC）做侧栏切换，新增方向色 token；Labs 改名 Write-ups，加 “On the bench”。去掉导航计数、筛选胶囊、分层分组与首页两列网格（NavCount、FilterChip、LayerGroup、CardGrid2）；新增 SimpleCard、CardGrid3、Tracks、SectionRail、Breathe / LiveDot、UpcomingLabRow、FlagTimeline。项目页删去 Overview 与 “What this project demonstrates”，加侧边章节导航；write-up 改为 Summary / Analysis / Response 三段式。
- 新增 6 篇 write-up（XXE Infiltration、DanaBot、Ramnit、IcedID、Yellow RAT、GrabThePhisher），类别加入 Endpoint forensics 与 Threat intel；补充无时间戳 lab 的时间线写法与截图打码规则。
- 去掉 “On the bench” 与进行中的 lab（WebStrike）：首页与 Write-ups 页只列已发布的 write-up；删除 UpcomingLabRow、LiveDot（`live-pulse`）与 `status-pill.queued`。
- Write-ups 页改为可筛选的总览：类别筛选标签（CategoryFilter）、低饱和类别色（`cat-*` token、CategoryLabel：圆点 + 行左 3px 边条），表格按类别分组并删去日期列，列宽固定。
- 部署防缓存：`build.py` 给本地 CSS / JS 链接加内容哈希版本号（`?v=…`），部署后浏览器立即取新文件。
- Write-ups 表格每行的分类圆点改为慢呼吸（按分类色，相邻行错开起点）；筛选标签上的圆点保持静止。
- 首页 “Latest write-ups” 与 Write-ups 表格统一：日期换成呼吸的类别标记，行左加类别色边条；筛选标签 All 前也加圆点（`azure`）。
- Write-ups 页表格下加 Tools 手风琴（ToolAccordion，数据在 `data/tools.json`）：每个工具一张卡，展开是 命令 / 用途 / 用在哪 三列；每行可直链（`#tool-<tool>-<row>`），Used in 链接落到 write-up 里那一步（`#use-<tool>-<row>`，UseAnchor），`build.py` 检查每个锚点都存在。Ramnit 补上 `windows.info` 与 `ls dump | grep -i chrome`。
- 所有截图由 `build.py` 写上实际宽高，页面内跳转（Flag、Used in 链接）不再因截图加载而偏移。
- 新增 3 篇 write-up（Reveal、AWS Raid、3CX Supply Chain），类别加入 Cloud forensics（`cat-cloud`）；Tools 加 Splunk 卡，Volatility 3、VirusTotal、Command line 补上这 3 篇的命令。
- 新增 write-up PhishStrike（Threat intel，Medium，track 为 SOC Tier 2）；Tools 新增 PhishTool、URLhaus、ANY.RUN、CyberChef 四张卡，VirusTotal 与 KQL 各加一行。截图里的真实寄件邮箱和 Telegram bot token 已打码。
- write-up 结构并入笔记模板：Summary 加 Starting hypothesis 与 Pivot chain 两张表，新增第四段 Method review（`#method`）。第一篇按新结构写的是 BRabbit（Threat intel，Medium）；Tools 在 PhishTool、VirusTotal、ANY.RUN、CyberChef、KQL 下加了它的行。


## Token 参考

### 颜色

| Token | Light | Dark | 用途 |
|---|---|---|---|
| `--bg` | `#eef0f3` | `#0b1220` | 页面底色（body）；也用作 tag 的填充色。light 为低眩光冷灰（亮度约 0.87），适合长时间阅读与强光环境。 |
| `--surface` | `#f8f9fa` | `#111a2b` | 导航栏、项目卡片、KPI、图表框、次按钮、默认 badge、主题切换按钮的底色。light 用灰白而非纯白，避免大面积反光。 |
| `--surface-tint` | `#e6eef6` | `#0f2238` | Azure 色调浅底：azure badge、related-box 的填充。 |
| `--ink` | `#1b2230` | `#f2f4f7` | 标题与正文主色，读于 bg / surface / surface-tint 上（light ≥13.9:1，比纯近黑更柔和；dark ≥14:1）。 |
| `--ink-soft` | `#465062` | `#b4bdcb` | 导语、卡片正文、导航链接、表格单元格、主题切换按钮图标；读于 bg / surface（≥7:1）。 |
| `--ink-faint` | `#5d6676` | `#8d97a8` | 辅助信息：tag、meta 行、表头、图注、页脚、pending badge；读于 bg / surface（≥5:1）。不要用于 surface-tint 以外的彩色底。 |
| `--line` | `#dadee4` | `#1f2a3d` | 装饰性分隔线与卡片描边（1px）。非功能性边框，不要求 3:1。 |
| `--line-strong` | `#c5cbd3` | `#2c3a52` | 次按钮、主题切换按钮描边、表头下边线、pending badge 的虚线描边。注意：在 surface 上约 1.55:1，低于控件边框 3:1；这些控件靠文字、图标与 hover 色识别。 |
| `--azure` | `#115ea3` | `#5aa9e6` | 品牌主色：链接、主按钮底、eyebrow、nav-mark 的 Lyu、KPI 数字、卡片 hover 描边、主题切换按钮 hover。链接读于 bg / surface（light 5.8–6.3:1，dark 6.6:1）。 |
| `--azure-bright` | `#0f6cbd` | `#7dbdf0` | hover 态（链接、主按钮）与焦点环（2px，offset 2px），在所有底色上 ≥3:1。 |
| `--on-azure` | `#ffffff` | `#0b1220` | 【补充】主按钮上的文字，读于 azure / azure-bright。dark 主题中 azure 变亮，故改用深色字。 |
| `--azure-line` | `#b8d9f0` | `#1f4a70` | 【补充，原为硬编码】azure badge 与 related-box 的描边。 |
| `--verified` | `#0b6e4f` | `#4fc79a` | “已验证/已完成”信号：verified badge、status pill 的文字；读于 verified-tint（light 5.4:1）。始终配合 ✓ 字形或文字，不单靠颜色。 |
| `--verified-tint` | `#e3f1ea` | `#0e2a22` | verified badge 与 status pill 的填充。 |
| `--verified-line` | `#bee3d2` | `#1e5a45` | 【补充，原为硬编码】verified badge 的描边。 |
| `--warn` | `#a84d08` | `#f5a54a` | 进行中状态：in-progress pill 文字、progress-banner 圆点；读于 warn-tint（light 4.95:1）。 |
| `--warn-tint` | `#fbefdc` | `#2a1d0c` | 【补充，原为硬编码】in-progress pill 与 progress-banner 的填充。 |
| `--warn-line` | `#ffd9a0` | `#5a3d14` | 【补充，原为硬编码】progress-banner 描边。 |
| `--warn-ink` | `#92400e` | `#f8c27a` | 【补充，原为硬编码】progress-banner 正文，读于 warn-tint（light 7.3:1）。 |
| `--warn-ink-strong` | `#78350f` | `#fcd9a8` | 【补充，原为硬编码】progress-banner 中的 strong 强调。 |
| `--track-iam` | `#B4500A` | `#F29A5A` | IAM 方向色（橙）：方向圆点、选中的侧栏选项、面板描边与标题、卡片 hover 描边与 trim。只用于方向识别。 |
| `--track-iam-tint` | `#FBEDE3` | `#2A1A0F` | IAM 面板与选中选项的底色。 |
| `--track-cloud` | `#1D7A46` | `#5CC98D` | Cloud and AI 方向色（绿），用法同上。 |
| `--track-cloud-tint` | `#E4F2EA` | `#0F2A1C` | Cloud and AI 面板与选中选项的底色。 |
| `--track-soc` | `#115EA3` | `#5AA9E6` | Blue team / SOC 方向色（蓝，与 `azure` 同值），用法同上。 |
| `--track-soc-tint` | `#E6EEF6` | `#0F2238` | Blue team / SOC 面板与选中选项的底色。 |
| `--cat-network` | `#3F6893` | `#8AACD8` | Network forensics 类别色（灰蓝）：类别圆点、行左边条、选中的筛选标签。 |
| `--cat-network-tint` | `#E8EFF6` | `#152234` | Network forensics 选中筛选标签的底色。 |
| `--cat-endpoint` | `#6A53A0` | `#B09BE0` | Endpoint forensics 类别色（灰紫），用法同上。 |
| `--cat-endpoint-tint` | `#EFEBF7` | `#1F1931` | Endpoint forensics 选中筛选标签的底色。 |
| `--cat-intel` | `#2F776D` | `#74C2B6` | Threat intel 类别色（灰青），用法同上。 |
| `--cat-intel-tint` | `#E4F1EF` | `#112724` | Threat intel 选中筛选标签的底色。 |
| `--cat-cloud` | `#94476A` | `#E39BBB` | Cloud forensics 类别色（玫瑰灰），用法同上。 |
| `--cat-cloud-tint` | `#F6EAF0` | `#2A1522` | Cloud forensics 选中筛选标签的底色。 |

### 字体样式

| 样式 | 族 | 字号 / 行高 / 字重 | 字距 | 用途 |
|---|---|---|---|---|
| `display-hero` | display | 44px / 1.15 / 700 | -0.01em | 首页与项目页 hero 的 h1，max-width 15ch（项目页 24ch）。 |
| `display-hero-mobile` | display | 32px / 1.15 / 700 | -0.01em | ≤640px 时的 hero h1。 |
| `heading-section` | display | 26px / 1.15 / 700 | — | section-head 的 h2。 |
| `heading-card` | display | 19px / 1.15 / 700 | — | 项目卡片 h3。 |
| `kpi-figure` | display | 28px / 1.1 / 700 | — | KPI 数字，颜色 azure。 |
| `lede` | body | 18px / 1.6 / 400 | — | hero 导语，ink-soft，max-width 56ch。 |
| `body` | body | 16px / 1.6 / 400 | — | 默认正文。 |
| `body-card` | body | 15px / 1.6 / 400 | — | 卡片描述、decision-list 标题。 |
| `ui-strong` | body | 14.5px / 1.6 / 600 | — | 按钮、card-link、related-box 链接。 |
| `body-small` | body | 14.5px / 1.6 / 400 | — | 表格、callout 正文、decision-list 说明。 |
| `nav-link` | body | 14px / 1.6 / 500 | — | 导航链接，ink-soft，hover 变 azure 无下划线。 |
| `caption` | body | 13.5px / 1.6 / 400 | — | 图注，ink-faint。 |
| `kpi-label` | body | 13.5px / 1.4 / 400 | — | KPI 数字下的说明，ink-soft。 |
| `mark` | mono | 14px / 1.6 / 600 | 0.02em | 导航文字标（nav-mark），Lyu 用 azure。 |
| `eyebrow` | mono | 12.5px / 1.6 / 400 | 0.08em | hero 上方的眉标，大写，azure，前接 18px 短横线。 |
| `badge` | mono | 12.5px / 1.6 / 500 | 0.01em | 认证与技术 badge。 |
| `meta` | mono | 13px / 1.6 / 400 | — | 项目页 meta-row，ink-faint。 |
| `tag` | mono | 11.5px / 1.6 / 400 | — | 卡片技术标签，ink-faint 于 bg。 |
| `table-head` | mono | 11.5px / 1.6 / 400 | 0.05em | metrics / stack 表头，大写。 |
| `pill` | mono | 11px / 1.6 / 600 | 0.06em | status pill，大写单词。 |

### 间距

| Token | 值 | 用途 |
|---|---|---|
| `--space-4` | `4px` | status pill 纵向内边距；decision-list 标题下间距。 |
| `--space-6` | `6px` | badge 纵向内边距、badge 字形间隙、KPI 标签上间距。 |
| `--space-8` | `8px` | tag 间距。 |
| `--space-10` | `10px` | badge 间距、eyebrow 横线间隙、pill 横向内边距、表头纵向内边距。 |
| `--space-12` | `12px` | badge 横向内边距、卡片标题下间距、表格单元格纵向内边距。 |
| `--space-14` | `14px` | CTA 间距、KPI 网格间距、表格单元格横向内边距、section 标题与说明的间距（给 trim 留位）、badge 行下 trim 的位置。 |
| `--space-16` | `16px` | 卡片内段落/tag 行下间距、decision-list 行内边距、callout 纵向内边距。 |
| `--space-18` | `18px` | eyebrow 下间距、KPI 横向内边距。 |
| `--space-20` | `20px` | 卡片网格间距、按钮横向内边距、导语上间距、callout 横向内边距、内容块上边距。 |
| `--space-24` | `24px` | 页面左右 gutter、diagram-block 内边距、related-box 横向内边距。 |
| `--space-28` | `28px` | 项目卡片内边距、badge 行上间距、导航链接间距、KPI 行上间距。 |
| `--space-32` | `32px` | progress-banner 下间距。 |
| `--space-36` | `36px` | CTA 行上间距、section-head 下间距。 |
| `--space-40` | `40px` | 页脚上内边距。 |
| `--space-48` | `48px` | 移动端 section 纵向内边距、移动端 hero 底部。 |
| `--space-64` | `64px` | section 纵向内边距、桌面 hero 底部、移动端 hero 顶部。 |
| `--space-96` | `96px` | 桌面 hero 顶部内边距。 |

### 圆角

| Token | 值 | 用途 |
|---|---|---|
| `--radius` | `10px` | 按钮、项目卡片、KPI、diagram-block、callout、截图框。 |
| `--radius-sm` | `6px` | tag。 |
| `--radius-pill` | `999px` | badge 与 status pill。 |
| `--radius-round` | `50%` | progress-banner 的状态圆点。 |

### 阴影

| Token | Light | Dark | 用途 |
|---|---|---|---|
| `--shadow-raised` | `0 1px 2px rgba(16,24,40,.04), 0 4px 8px -2px rgba(16,24,40,.06), 0 16px 32px -8px rgba(17,94,163,.12)` | `0 1px 2px rgba(0,0,0,.30), 0 4px 8px -2px rgba(0,0,0,.35), 0 16px 32px -8px rgba(0,0,0,.50)` | 项目卡片 hover / focus-visible，唯一的阴影。 |

### 布局

| Token | 值 | 用途 |
|---|---|---|
| `--wrap-max` | `920px` | .wrap 最大宽度。 |
| `--nav-height` | `64px` | sticky 导航高度（桌面）。≤640px 时导航变两行，高度自适应（约 91px）。 |
| `--scroll-offset` | `88px` | [id] 的 scroll-margin-top，避免锚点被导航遮挡；≤640px 时为 116px。 |
| `--breakpoint-sm` | `640px` | 唯一断点：≤640px 缩小 hero 与 section 间距，导航变两行（文字标 + 切换按钮 / 链接）。 |
| `--border-hairline` | `1px` | 所有描边与分隔线。 |
| `--border-accent` | `3px` | note-box 左侧强调边（仅此一处）。 |
| `--focus-ring` | `2px` | 焦点环宽度与 offset，颜色 azure-bright。 |
| `--measure-lede` | `56ch` | hero 导语最大行宽。 |
| `--measure-section` | `60ch` | section-head 说明最大行宽。 |
| `--measure-title` | `15ch` | 首页 hero h1 最大宽度（项目页 24ch）。 |

### 字体族

| 变量 | 栈 |
|---|---|
| `--font-display` | `"Space Grotesk", sans-serif` |
| `--font-body` | `"IBM Plex Sans", sans-serif` |
| `--font-mono` | `"IBM Plex Mono", monospace` |

## 组件

| 组件 | 分组 | 说明 |
|---|---|---|
| `Badge` | Identity | 认证与技术栈的胶囊标签，系统的签名元素，有 default / azure / verified / pending 四态。 |
| `Briefing` | Content | 项目页的 60 秒简报：六张可翻页幻灯片，默认自动播放，给非技术读者。 |
| `Button` | Actions | 两种按钮：主按钮（azure 实底）与次按钮（surface 描边）。 |
| `Callout` | Content | 三种提示框：related-box（相关项目）、note-box（方法/限制说明）、progress-banner（进行中提示）。 |
| `DataTable` | Content | 项目页的 metrics / stack 表格：mono 大写表头，首列加深。 |
| `DecisionList` | Content | 设计决策记录：每项一个粗体结论 + 一句理由，行间 `line` 分隔。 |
| `DiagramBlock` | Content | Mermaid 图或截图的承载框，下接图注。 |
| `Eyebrow` | Identity | 标题上方的 mono 大写眉标，前接 18px 的 azure 短横线。 |
| `Hero` | Layout | 页面开头：eyebrow + h1 + 导语 + badge 行 + CTA 行。 |
| `Kpi` | Content | 项目页的关键指标格：大号 azure 数字 + 一行说明。 |
| `MetaRow` | Content | 项目页 hero 下的 mono 元信息行（时间、平台、角色）。 |
| `ProjectCard` | Content | Architecture 页面板里的项目卡片，整张卡是一个链接：标题 + 状态胶囊、summary、全部 tag。CTA 为 “View details →”（已完成项目另有 “60-sec briefing →”），规划中项目为 “Read the design →”。规划中且还没有设计页的项目是 `div.project-card.no-page`：没有 CTA，hover 不浮起。`data-status` 为 shipped / planned。首页用 `SimpleCard`。 |
| `SectionHead` | Layout | section 的 h2 与一段说明。 |
| `SiteFooter` | Layout | 页脚：版权与 GitHub / LinkedIn / Email 链接，用 “·” 分隔。 |
| `SiteNav` | Layout | 顶部 sticky 导航，由 `build.py` 生成，每页一致：左侧文字标 HanqinLyu（链接回首页），右侧 Architecture、Write-ups、Certifications、About、Contact（不带计数），最后是 “Resume ↓” 小号次按钮与主题切换按钮；≤640px 变两行，Resume 与主题按钮在第一行右上。 |
| `StatusPill` | Identity | 项目卡片右上角的状态胶囊：一个大写单词说明项目对安全做了什么。未完成的项目用 `.in-progress`（`warn` 色）。 |
| `Trim` | Motion | 柜门拉手式强调动效：标题下一对短条，打开后淡出。 |
| `ThemeToggle` | Actions | 浅色 / 深色主题切换按钮：月亮 / 太阳图标，记住访客选择。 |
| `Tag` | Identity | 项目卡片底部的技术关键词，比 badge 更轻。 |
| `NavActive` | Layout | 当前页导航项：`aria-current="page"`，`ink` 色、600 字重，下方 2px `azure` 短条（`::after`，不改变排版）。详情页与 lab 笔记高亮其父级 Projects / Labs；首页不高亮。 |
| `ButtonSmall` | Actions | `.btn.btn-sm`：13.5px、5px × 12px 内边距，用于导航里的 “Resume ↓”。 |
| `BadgeLink` | Identity | `a.badge.link`：链接形态的 badge（首页 “All certifications →”）；另有 `.badge.in-progress`（`warn` 色，前缀 ○）表示进行中的认证。 |
| `HeadRow` | Layout | 首页 section 标题行：左 h2，右 `head-link`（“Full architecture – 8 projects →”“All write-ups →”）。 |
| `PageHero` | Layout | 列表页 hero（`.hero.page-hero`）：上下 64 / 40px，h1 40px、最宽 24ch；手机端 30px。 |
| `LabRow` | Content | 首页 “Latest write-ups” 列表的一行，整行是一个链接（`data-cat`）：类别标记（CategoryLabel，圆点慢呼吸，宽 150px）、标题、技术 tag、工具 tag、“Read →”；行左 3px 类别色边条，与 Write-ups 表格一致；hover 时 `surface-tint` 底。不显示日期。 |
| `SimpleCard` | Content | 首页 “What happened” 的方向简卡：`a.project-card.simple-card[data-track]`，只有方向名（前面一个方向色慢呼吸圆点）、`h3.trim` 标题、一句 teaser；没有状态、tag 和 CTA。hover 描边与 trim 用方向色。 |
| `CardGrid3` | Layout | `.card-grid.cols-3`：首页三张方向简卡，三列；≤760px 变一列。三张卡的圆点呼吸错开 1.2s。 |
| `Tracks` | Layout | Architecture 页：左侧 210px sticky 的 `track-list[role=tablist]`（每个 `track-tab` 有方向名与项目数，选中时方向色左边条与底色），右侧 `track-panel[role=tabpanel]`（方向色描边与底色、方向标题、一句说明、单列卡片）。悬停 90ms、点击、聚焦、方向键都会切换，`#iam` / `#cloud` / `#soc` 可直达。无 JS 时隐藏侧栏、所有面板依次显示。≤760px 侧栏变成顶部三列。 |
| `SectionRail` | Layout | 项目页与 write-up 右侧固定的章节导航（`toc.js`）：从 `section[id][data-toc]` 生成，至少 3 节才出现；每节一条 14px 短条，当前节 28px `azure`，悬停或聚焦时显示文字标签。滚过 hero 后淡入；点击当前节会重播标题 trim。≤1100px 缩小。 |
| `Breathe` | Motion | 状态呼吸灯：`breathe` 慢呼吸（3.6s）表示“在线 / 已验证”，用于方向圆点、已发布 write-up 的分类圆点（首页列表与 Write-ups 表格）、证书 ✓。相邻元素错开起点；reduced-motion 下静止。 |
| `FlagTimeline` | Content | write-up Summary 里的竖向时间线 `ol.flag-timeline`：每行时间（mono）、角色（mono 大写，如 Victim / Attacker / Target）、一句事件、一个或几个 `a.flag-chip`（⚑ Flag N，跳到 `#flag-N`）。攻击者出手的行加 `.is-attacker`，圆点与角色用 `warn`。≤640px 变两行布局。 |
| `FlagStep` | Content | write-up Analysis 的一步：`article.flag-step#flag-N`，标题前一个 `flag-chip`，接过滤器、发现、截图和 “↑ Timeline”。从时间线跳来时左侧 `azure` 边条亮起、底色闪一下。 |
| `StatRow` | Content | Labs 页 hero 的 3 个统计：大号 `azure` 数字 + mono 大写说明，由 `build.py` 计算。 |
| `TableBox` | Content | `.table-box`：`surface` 底、`line` 描边、圆角，内部可横向滚动（`role="region"`、`tabindex="0"`）；lab 表格最小宽 760px、`table-layout: fixed`，后四列定宽，筛选时列不跳动。这是手机端唯一允许横向滚动的地方。 |
| `CategoryFilter` | Actions | Write-ups 表格上方一排 `button.filter-chip`（`aria-pressed`）：All 与每个类别各一个，带篇数；每个标签前一个圆点（类别用类别色，All 用 `azure`），选中时类别色描边、文字与 tint 底（All 用 `azure`）。一次只选一个；选择写进 URL hash（`labs.html#intel`），可直接分享；右侧 `filter-status` 读出 “Showing 3 of 9”。没有 JavaScript 时整排隐藏、表格全显示。 |
| `ToolAccordion` | Content | Write-ups 页表格下的 Tools：每个工具一张 `.tool-card`（与 TableBox 同底、描边、圆角），标题是 `button.tool-head`（`aria-expanded` / `aria-controls`）：工具名（display 字体）、一句说明、mono “Used in N labs”、16px 描边 chevron（展开时转 180°）。展开是 `metrics-table` 三列：命令（行内 `code`，`tools.json` 里也可写 `**粗体**`）/ 用途 / Used in 链接。默认收起；右上 “Expand all / Collapse all” 一次切换全部，单张开合时文字跟着变。每行 `tr#tool-<tool>-<row>` 可直链，打开时自动展开那张卡、滚到该行，行底 `surface-tint` + 左侧 `azure` 边条。N 来自 `labs.json` 的 `tools`（Command line、KQL 不在其中，按行里链接的 lab 数）。KQL 的查询只写进了 write-up、没在 lab 里运行过，所以它的标签和最后一列写 “Written for”，不写 “Used in”（`tools.json` 的 `verb`）。无 JS 时全部展开、隐藏切换按钮。≤640px 行变成上下堆叠。 |
| `UseAnchor` | Content | write-up 里 `span.use-anchor#use-<tool>-<row>`（0 高，放在那一步的代码块或段落前），Tools 的 Used in 链接落在这里；命中时所在 `FlagStep` 亮起左侧 `azure` 边条，与 `#flag-N` 相同。锚点名发布后不改。 |
| `CategoryLabel` | Content | 表格类别列的 `span.cat-label`：8px 类别色圆点 + `ink-soft` 文字；所在行 `tr[data-cat]` 的第一格左侧有 3px 类别色边条。不整行涂色。 |
| `CertRow` | Content | 认证行：状态 badge（`verified` ✓ / `in-progress` ○，最小宽 112px）、官方全名、mono 元信息（签发方 · 日期 · 分数）、“Verify →”（有 URL 时才出现）。 |
| `CodeBlock` | Content | lab 笔记里的 Wireshark 过滤器与 KQL：`pre.code-block`，mono 13px、`surface` 底、`line` 描边、圆角，内部横向滚动且可键盘聚焦。同页的行内 `code` 为小号描边胶囊。仅作用于 `body.write-up`。 |
| `Prose` | Content | lab 笔记正文 `.prose`：最宽 760px，h3 18px，列表与段落间距统一；配合 `.table-scroll`（表格横向滚动）与 `.fact-list`（摘要框里的要点）。 |

每个组件的完整用法见在线版；类名与样式见 `style.css`（补充项的 token 化版本见在线版 `components/bundle.css`）。
