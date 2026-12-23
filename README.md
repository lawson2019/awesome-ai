# awesome-ai

**给中文读者的人工选型索引：不从「有哪些」开始，从「该用哪个、能做什么」开始。**

这不是又一个把链接堆在一起的 awesome list。每条收录都经过人工核对，配一段 150–250 字、人工整理的项目介绍，讲清定位、核心能力与使用场景；star、最后提交、许可由脚本每日抓取。你可以按类型、二级分类、使用场景和硬指标筛选，把时间花在做决定上，而不是翻仓库。

- **收录 1882 条**开源 AI 项目与开放权重模型
- **8 个类型 / 43 个二级分类 / 7 个使用场景**，支持多归属
- 每条带真实抓取的 star 快照、最后提交、许可，以及 150–250 字项目介绍

[在线站点](https://lawson2019.github.io/awesome-ai/) · [数据面板](/stats/) · [关于与收录标准](/about/) · [RSS 订阅](/feed.xml) · [提名新项目](https://github.com/lawson2019/awesome-ai/issues/new/choose)

![awesome-ai](docs/banner.svg)

---

## 30 秒看懂

| 它是 | 它不是 |
| --- | --- |
| 给中文读者做选型用的索引：先判断「该不该用、能做什么」，再点进仓库 | 按收录时间堆链接的大仓库 |
| 每条 150–250 字项目介绍人工整理，讲清定位、能力与场景 | 机器搬运 README 第一段的聚合站 |
| 分类回答「它是什么」，场景回答「拿它干什么」 | 只有一级标签、跨类目没法比的清单 |
| 开放数据（CC0-1.0），可自由二次分发 | 付费收录、刷量换位置的榜单 |

## 统计口径（先看这个，避免数错）

- **项目数（条目数）**：去重后的仓库 / 开放权重模型数量，当前 **1882 条**。一条记录对应一个 id、一个仓库或模型入口。
- **归属数**：一个项目可以同时属于多个类型、二级分类或场景（见下文「多归属规则」）。侧栏、chips、统计页的分类计数按**归属数**累加，所以类型 / 二级 / 场景的计数之和会**大于**项目总数；同一张卡片在列表里只出现一次，不会重复渲染。
- **star 是抓取快照，不是实时值**；Hugging Face 点赞与下载量以抓取时点为准。详见 [关于页的数据口径与使用说明](https://lawson2019.github.io/awesome-ai/about/)。

## 为什么不缺另一份 awesome list

这个赛道不缺清单，缺的是**能用来做决定的清单**。抓取当天的横向对照：

| 项目 | 覆盖 | 状态 |
| --- | --- | --- |
| [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | 只有 MCP | 单人维护，事实上的 MCP 入口 |
| [Hannibal046/Awesome-LLM](https://github.com/Hannibal046/Awesome-LLM) | 通用 LLM | 长期停更 |
| [yzfly/Awesome-MCP-ZH](https://github.com/yzfly/Awesome-MCP-ZH) | 中文 MCP | 中文赛道第一，但只做 MCP |
| 中文 Agent / Skill 汇总 | 单类目 | 没有跨类目的选型层 |

结论很直接：**MCP 单类目已经饱和，通用清单在停更，中文 × 跨类目 × 带维护数据这一格是空的。**

所以这里只做三件别人没做的事：

1. **两级分类**：8 个类型，每个类型再分二级（模型 → LLM / 多模态模型 / 语音识别 / 嵌入与重排 / 端侧小模型；Agent → 编排架构 / Agent Harness / ADE 工作台 / 多智能体 / 编码与开发 …；工具与协议 → MCP / Skill / 浏览器操作 / 电脑操作 …）。「模型」这个词对要做选型的人太大，得往下切一层。
2. **只留两个硬指标**：近 30 天更新、1000 星以上。没有「生产/观察」这类主观标签，状态由 star、最后提交、许可、部署形态与文档语言共同说明。
3. **写清楚项目**：每条 150–250 字项目介绍说明定位、核心能力和适用场景；许可、最后提交、部署形态都在卡片和详情页上，不用点进仓库才发现半年没更新。

## 类型与二级分类（8 / 43）

| 类型 | 二级分类 |
| --- | --- |
| 模型 | LLM · 多模态模型 · 语音识别 · 嵌入与重排 · 端侧小模型 |
| Agent | 编排架构 · Agent Harness · ADE / 工作台 · 多智能体 · 个人助理 · 编码与开发 Agent · 移动端 Agent · 垂直与办公 Agent · 记忆 |
| 工具与协议 | MCP 服务 · MCP 开发与生态 · Skill · 交互协议（AG-UI / A2A / A2UI） · 爬虫与采集 · 浏览器操作 · 电脑操作 |
| 检索与知识 | RAG 框架 · 文档解析 · 向量库 · GraphRAG |
| 推理与训练 | 推理引擎 · 推理服务与部署 · API 网关与路由 · 端侧推理 · 微调与对齐 · 分布式与数据 |
| 评测与观测 | 评测基准 · 评测框架 · 安全与红队 · 可观测与追踪 |
| 生成媒体 | 图像生成 · 视频生成 · 代码生成视频 · 语音音频 · 3D 与数字人 |
| 清单 | 综合清单 · 垂直清单 · 中文与路线 |

### Agent 下三个容易混的二级

- **编排架构**：定义 Agent / 多 Agent 怎么流转，重点是图、角色、handoff、状态机与工作流。LangGraph、Google ADK 属于这类；CrewAI、AutoGen 归「多智能体」。
- **Agent Harness**：包在模型外面的单 Agent 运行外壳，重点是循环、上下文、工具、权限、沙箱与会话。DeepSeek Harness、Claude Agent SDK、Strands SDK、Flue、DeerFlow 属于这类。
- **ADE / 工作台**：创建、运行、检查 Agent 的开发环境，包含 Agentic IDE、桌面工作台与控制台。Stagewise、ThinkRail、OpenSumi、Void、Nezha、SideX 属于这类。

`多智能体` 按角色协作组织，保持独立；`编码与开发 Agent` 只放具体的编码 Agent 与 IDE 编码插件，不再混入 ADE。

### 「记忆」二级的边界

`记忆` 收的是**记忆基础设施**：长期记忆存储、记忆检索 / 召回层、跨会话记忆管理这类给 Agent 提供记忆能力的组件。它**不算编排框架**——编排架构解决「Agent 怎么流转、谁调用谁」，记忆组件解决「记住什么、怎么取回」，即使项目同时带一点工作流胶水代码，主用途是记忆层就归 `记忆`。反过来，只在编排框架里内置了一个记忆模块、主体仍是流转框架的，留在 `编排架构`，不拆到记忆。

## 多归属规则

选型时经常遇到「它到底算 A 还是 B」。与其二选一，不如让主分类保留身份、次归属表达跨界，但严格限量：

- **类型**：1 个主类型 + 最多 2 个次类型；
- **二级分类**：1 个主二级 + 最多 2 个次二级，次二级必须落在对应次类型里；
- **场景**：1 个主场景 + 最多 1 个次场景；
- **主分类置首**：列表、面包屑、详情页 SPEC 都先展示主分类，次归属用 `+N` 标注；
- 只有确实服务两个选型决策才加次归属，纯工具不硬塞。

例如 MCP Server 可同时属于「MCP 服务 / MCP 开发与生态」，Agent 框架可同时属于「编排架构 / 多智能体」，Manim 主「内容创作」、次「学习与教学」。

## 使用场景（7 个）

类型回答「它是什么」，场景回答「拿它干什么」。一个主场景，最多再加 1 个次场景；筛选区最上方可一键切换，URL 参数 `?scene=` 可直接分享。

| 场景 | 说明 | 条目（归属数） |
| --- | --- | --- |
| [编程开发](https://lawson2019.github.io/awesome-ai/?scene=编程开发) | 写代码、代码审查、IDE 与编码 Agent、开发者工具 | 465 |
| [工作与生活](https://lawson2019.github.io/awesome-ai/?scene=工作与生活) | 办公文档、会议、助理、客服销售、个人生活 | 201 |
| [研究与分析](https://lawson2019.github.io/awesome-ai/?scene=研究与分析) | 论文、推理、RAG、知识库、评测与数据分析 | 442 |
| [内容创作](https://lawson2019.github.io/awesome-ai/?scene=内容创作) | 图像、视频、音频、3D、设计与写作 | 354 |
| [学习与教学](https://lawson2019.github.io/awesome-ai/?scene=学习与教学) | 教程、课程、清单、路线与面试 | 121 |
| [数据与自动化](https://lawson2019.github.io/awesome-ai/?scene=数据与自动化) | 爬虫、浏览器与电脑操作、RPA、数据管道 | 106 |
| [模型与部署](https://lawson2019.github.io/awesome-ai/?scene=模型与部署) | 推理引擎、网关、量化、端侧、训练与运维 | 219 |

## 标记规则

- **历史参考**：最后提交距今超过 365 天，或仓库已归档 / 停止维护的条目，会被标注为「历史参考」。它留在库里是为了追溯同类项目的演进和替代关系，**不代表推荐现在直接采用**；详情页会同时给出最后提交时间与同类替代。
- **不做增速榜**：日/周/月 star 增速榜已下线（快照不足时容易变成「积累中」占位，徒增噪音）。star 只作为当前值展示，排序只有星数 / 最后提交 / 名称三种。

## 站点能力

- **侧栏双视图**：左侧可切换「按类型 / 按场景」，场景视图按 7 个使用场景导航，并与类型、硬指标筛选叠加。
- **类型 + 二级分类**：左侧类型，选中后出现二级 chips，带实时计数。
- **多归属**：筛选与统计按归属数计数，卡片只出现一次，标签区用 `+N` 标次归属。
- **中英切换与浅色主题**：页头 `EN` / `LIGHT` 按钮，`?lang=en`、`?theme=light` 可直接分享，选择记在 localStorage；界面 chrome、筛选、SPEC 与档案页标签切换，项目介绍保持中文原文。
- **筛选写进 URL**：`?type=模型&sub=LLM&quality=recent&sort=stars&q=` 可以直接分享，刷新不丢筛选。
- **项目 Logo**：构建时抓仓库所属账号的 GitHub 头像，抓不到回落 GitHub 图标。
- **模型权重入口**：开源模型条目直挂 Hugging Face / ModelScope，点开就能下载。
- **详情页**：SPEC 表（star / 7 日 / 30 日 / 最后提交 / 许可 / 类型 / 二级 / 部署 / 文档 / 仓库）、150–250 字完整项目介绍、同类替代。
- **开放数据**：全量条目导出为 [`/data/entries.json`](https://lawson2019.github.io/awesome-ai/data/entries.json)，精简字段版为 `/data/entries-lite.json`，CC0-1.0 释出；另有一组面向外部 Agent 的静态检索接口（见下节）。
- **像素风 UI**：Fusion Pixel 12px 字体（SIL OFL 1.1），32px 网格、硬阴影、CRT 扫描线、零圆角。

> 站点目前不提供账号体系、评分、收藏、站内评论与真实访问量统计；也不做付费收录。

## 给外部 Agent 的检索入口（静态 API）

站点每次构建时自动生成一组只读 JSON 接口，全部托管在 GitHub Pages、带 `Access-Control-Allow-Origin: *`、无需 API Key，适合外部 Agent / LLM 用 1–3 次小请求完成检索：

- **先读 [`/llms.txt`](https://lawson2019.github.io/awesome-ai/llms.txt)**：给 LLM / Agent 的端点目录、推荐检索流程、分类 slug 与字段口径。
- **机器目录 [`/api/index.json`](https://lawson2019.github.io/awesome-ai/api/index.json)**：约 14 KB，含 8 类型 / 43 二级 / 7 场景的 slug、计数、端点模板与字段定义。
- **轻量搜索索引 `/api/search-index.json`**：全量条目（150–250 字项目介绍、标签、分类、指标、许可），下载一次后本地过滤；适合关键词 + 条件筛选。
- **分类 / 场景分片**：`/api/by-type/{slug}.json`、`/api/by-sub/{type_slug}/{sub_slug}.json`、`/api/by-scene/{slug}.json`，按需拉取小分片，不必加载整库。
- **单条详情 `/api/entries/{id}.json`**：完整 `summary`、`license`、指标与仓库链接。
- **兼容保留**：全量 `/data/entries.json` 与 `/data/entries-lite.json` 不删除；静态接口没有服务端 `?q=` 查询/分页，关键词检索需拉索引后本地过滤。

## 本地跑

只需要 Python 3.10+ 和 Jinja2，没有 npm、没有构建链。

```bash
pip install -r requirements.txt

# 1) 抓元数据（star / 最后提交 / 许可）+ 写当天快照
python scripts/fetch_meta.py
python scripts/snapshot.py

# 2) 抓项目 logo（可选，失败会退回 GitHub 图标）
python scripts/fetch_logos.py

# 3) 生成静态站到 dist/
python scripts/build.py

# 4) 本地预览
python -m http.server 8000 --directory dist
```

`fetch_meta.py` 走仓库公开页面 + commits atom feed + shields.io，不吃 REST 配额；失败保留旧值。

## 部署到 GitHub Pages

仓库已带 [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml)：push 到 `main` 后由 Actions 构建，再把 `dist/` 发布到 `gh-pages` 分支，Pages 从该分支取站点。

1. 首次部署：`gh-pages` 分支一出现，GitHub 会自动开通 Pages 并从该分支发布，**不需要手动改 Settings**。
2. 之后每次 push 自动构建；**每天 09:00（北京时间）**定时重抓 star、写快照、重算榜单。
3. 定时任务会把 `data/meta.json`、`data/history.json` 提交回 `main`（提交信息带 `[skip ci]`，不会触发循环构建）。
4. 项目页自动设置 `BASE_PATH=/<repo>`；用户页自动置空，不需要手改。

## 数据结构

一条记录长这样（`data/*.json`）：

```json
{
  "id": "deepseek-r1",
  "name": "DeepSeek-R1",
  "zh": "深度求索 R1",
  "repo": "deepseek-ai/DeepSeek-R1",
  "type": "模型",
  "sub": "LLM",
  "summary": "把长链推理做成开源权重，蒸馏小模型才是多数人的实际选择。按能力划分，它属于「模型 / LLM」方向，主要围绕通用语言理解、生成与推理展开。项目支持自托管部署，文档以中文为主。项目特征包括 中文团队、推理模型、开源权重。主要面向研究与分析场景，可用于论文、推理、RAG、知识库、评测与数据分析。该条目提供模型权重或模型卡，可用于本地推理、微调或应用集成。",
  "tags": ["中文团队", "推理模型", "开源权重"],
  "host": "yes",
  "doclang": "中文",
  "alt": ["deepseek-v3"],
  "scene": "编程开发",
  "also": {
    "types": ["检索与知识"],
    "subs": [["检索与知识", "RAG 框架"]],
    "scenes": ["研究与分析"]
  },
  "hubs": [
    { "k": "hf", "u": "https://huggingface.co/deepseek-ai/DeepSeek-R1" },
    { "k": "ms", "u": "https://modelscope.cn/models/deepseek-ai/DeepSeek-R1" }
  ]
}
```

| 字段 | 取值 | 说明 |
| --- | --- | --- |
| `type` | 上表 8 个类型 | 主类型，决定左侧导航 |
| `sub` | 该类型的二级分类 | 主二级，决定类型内的细筛 chips |
| `scene` | 7 个场景之一 | 主场景 |
| `summary` | 150–250 字字符串 | 中文项目介绍，客观说明定位、核心能力与使用场景 |
| `also` | `types` / `subs` / `scenes` | 次归属，受多归属上限约束，主分类置首 |
| `host` | `yes` / `partial` / `no` | 可自托管 / 部分 / 仅云端 |
| `doclang` | 中文 / 英文 / 双语 | 文档语言 |
| `alt` | `owner/repo` 数组 | 同类替代，构建时解析成内链 |
| `hubs` | `[{k,u}]` 数组 | 开源模型的权重入口（hf / ms） |

`data/meta.json` 是抓取产物、`data/history.json` 是每日 star 快照，都不要手改。

## 目录

```
awesome-ai/
├── data/                  # 条目数据文件 + meta.json + history.json
├── site/templates/        # Jinja2：base / index / entry / stats / about / 404 / macros
├── assets/                # style.css、app.js、字体子集、像素图标
├── scripts/
│   ├── taxonomy.py        # 8 类型 + 二级分类的唯一事实源
│   ├── fetch_meta.py      # 抓 star / 最后提交 / 许可（16 并发，失败保留旧值）
│   ├── fetch_hf.py        # 全量刷新 HF likes / downloads / 许可
│   ├── snapshot.py        # 每日 star 快照
│   ├── fetch_logos.py     # 抓项目 logo
│   ├── validate_data.py   # 数据校验
│   ├── sync_docs.py       # 同步 README / about 的派生计数
│   └── build.py           # 生成 dist/
├── docs/                  # 文档、截图与变更记录（daily-runbook.md 为每日收录手册）
├── growth/                # 场景选型内容与外部提交材料
└── .github/workflows/     # 构建 + 每日抓取
```

## 参与

不接受直接改数据的 PR——数据要过抓取和人工核对。提名、纠错、报 stale 都走 Issue，规则见 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [docs/community.md](docs/community.md)。

## 许可

- **代码**（`scripts/`、`assets/app.js`、模板）：MIT
- **内容与数据**（`data/`、生成的文本、站点文案）：CC0-1.0，随便用，不用署名；二次分发说明见 [docs/data-license.md](docs/data-license.md)
- **字体**：Fusion Pixel Font，SIL OFL 1.1，见 `assets/fonts/OFL.txt`

star 数是抓取值，不是实时值；star 不等于可用，请结合最后提交、许可与部署形态判断。

## 发布状态

- 仓库：<https://github.com/lawson2019/awesome-ai>
- 站点：<https://lawson2019.github.io/awesome-ai/>（已上线，push 到 `main` 即自动更新）
- 待办：仓库 Social preview 换成 `assets/og.png`

## 发布前要改的

1. 换仓库名或用户名时，全仓库搜 `lawson2019` 和 `awesome-ai` 同步替换。
2. 仓库 topics 建议：`awesome-list` `ai` `llm` `agents` `mcp` `chinese` `github-pages` `pixel-art`。
