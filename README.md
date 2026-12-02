# awesome-ai

**中文优先的 AI 开源索引。** 不从「有哪些」开始，从「该用哪个」开始。

8 个类型、42 个二级分类、7 个使用场景，共 **1618 条**，GitHub 仓库 star 过千、Hugging Face 模型按点赞与下载量收录。每条都带真实抓取的 star / 最后提交 / 许可，以及人工写的「已知的坑」。

[在线站点](https://lawson2019.github.io/awesome-ai/) · [数据面板](https://lawson2019.github.io/awesome-ai/stats/) · [提交条目](https://github.com/lawson2019/awesome-ai/issues/new/choose)

![awesome-ai](docs/banner.svg)

---

## 为什么不缺另一份 awesome list

这个赛道不缺清单，缺的是**能用来做决定的清单**。抓取当天（2026-11-30）的横向对照：

| 项目 | star | 覆盖 | 状态 |
| --- | --- | --- | --- |
| [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | 98.7k | 只有 MCP | 单人维护，日更，事实上的 MCP 入口 |
| [Hannibal046/Awesome-LLM](https://github.com/Hannibal046/Awesome-LLM) | 27.5k | 通用 LLM | 停更约 16 个月 |
| [yzfly/Awesome-MCP-ZH](https://github.com/yzfly/Awesome-MCP-ZH) | 7.9k | 中文 MCP | 中文赛道第一，但只做 MCP |
| 中文 Agent / Skill 汇总 | < 5k | 单类目 | 没有跨类目的选型层 |

结论很直接：**MCP 单类目已经饱和，通用清单在停更，中文 × 跨类目 × 带维护数据这一格是空的。**

所以这里不做「大而全的链接仓库」，做三件别人没做的事：

1. **两级分类**：8 个类型，每个类型再分二级（模型 → LLM / 多模态 / 语音识别 / 嵌入与重排 / 端侧小模型；Agent → 编排架构 / Agent Harness / ADE 工作台 / 多智能体 / 编码与开发 …；工具与协议 → MCP / Skill / 浏览器操作 / 电脑操作 …）。「模型」这个词对要做选型的人太大，得往下切一层。
2. **只留三个硬指标**：近 30 天更新、1 万星以上、上过日/周/月增速榜 TOP 30。没有「生产/有坑/观察」这类主观标签，状态由 star、最后提交、许可和「已知的坑」自己说话。
3. **写清楚坑**：许可、最后提交、已知限制都在卡片和详情页上，不用点进仓库才发现半年没更新。

## 类型与二级分类

| 类型 | 二级分类 |
| --- | --- |
| 模型 | LLM · 多模态模型 · 语音识别 · 嵌入与重排 · 端侧小模型 |
| Agent | 编排架构 · Agent Harness · ADE / 工作台 · 多智能体 · 个人助理 · 编码与开发 Agent · 移动端 Agent · 垂直与办公 Agent |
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

主分类只写一个，不按名字里有没有 SDK / IDE 硬分；确实跨类的项目再挂次归属：最多 2 个次类型、2 个次二级、1 个次场景，次二级必须落在该项目的类型里。比如 MCP Server 可同时属于「MCP 服务 / MCP 开发与生态」，Agent 框架可同时属于「编排架构 / 多智能体」，Manim 主「内容创作」、次「学习与教学」。纯工具不硬塞。

## 使用场景

类型回答「它是什么」，场景回答「拿它干什么」。一个主场景，最多再加 1 个次场景；筛选区最上方可一键切换。

| 场景 | 说明 | 条目 |
| --- | --- | --- |
| 编程开发 | 写代码、代码审查、IDE 与编码 Agent、开发者工具 | 401 |
| 工作与生活 | 办公文档、会议、助理、客服销售、个人生活 | 164 |
| 研究与分析 | 论文、推理、RAG、知识库、评测与数据分析 | 401 |
| 内容创作 | 图像、视频、音频、3D、设计与写作 | 293 |
| 学习与教学 | 教程、课程、清单、路线与面试 | 117 |
| 数据与自动化 | 爬虫、浏览器与电脑操作、RPA、数据管道 | 98 |
| 模型与部署 | 推理引擎、网关、量化、端侧、训练与运维 | 172 |

## 功能

- **侧栏双视图**：左侧可切换「按类型 / 按场景」，场景视图按 7 个使用场景导航，并与类型、硬指标筛选叠加。
- **类型 + 二级分类**：左侧类型，选中后出现二级 chips，带实时计数。
- **多归属**：一个项目最多 1 主 + 2 次类型、1 主 + 2 次二级、1 主 + 1 次场景；筛选与统计按归属数计数，卡片只出现一次，标签区用 `+N` 标次归属。
- **中英切换与浅色主题**：页头 `EN` / `LIGHT` 按钮，`?lang=en`、`?theme=light` 可直接分享，选择记在 localStorage；界面 chrome、筛选、SPEC 与档案页标签切换，1618 条摘要与「已知的坑」保持中文原文。
- **使用场景**：7 个「拿它干什么」的横切维度，排在筛选区第一行，URL 参数 `?scene=` 可直接分享。
- **三个硬指标**：近 30 天更新 / 1 万星以上 / 上过榜 TOP 30，三选一，可与类型、场景叠加。
- **筛选写进 URL**：`?type=模型&sub=LLM&quality=recent&sort=stars` 可以直接分享，刷新不丢筛选。
- **项目 Logo**：构建时抓仓库所属账号的 GitHub 头像，抓不到回落 GitHub 图标。
- **模型权重入口**：开源模型条目直挂 Hugging Face / ModelScope，点开就能下载。
- **Star 变化**：每天快照 star，档案页显示近 1 / 7 / 30 天增量；数据面板有日榜、周榜、月榜 TOP 30。
- **详情页**：SPEC 表（star / 7 日 / 30 日 / 最后提交 / 许可 / 类型 / 二级 / 部署 / 文档 / 仓库）、已知的坑、同类替代。
- **开放数据**：全量条目导出为 [`/data/entries.json`](https://lawson2019.github.io/awesome-ai/data/entries.json)。
- **像素风 UI**：Fusion Pixel 12px 字体（SIL OFL 1.1），32px 网格、硬阴影、CRT 扫描线、零圆角。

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

`fetch_meta.py` 走仓库公开页面 + commits atom feed + shields.io，不吃 REST 配额；1400+ 个仓库约 20 分钟，失败保留旧值。

## 部署到 GitHub Pages

仓库已带 [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml)：push 到 `main` 后由 Actions 构建，再把 `dist/` 发布到 `gh-pages` 分支，Pages 从该分支取站点。

1. 首次部署：`gh-pages` 分支一出现，GitHub 会自动开通 Pages 并从该分支发布，**不需要手动改 Settings**。
2. 之后每次 push 自动构建；**每天 09:00（北京时间）**定时重抓 star、写快照、重算榜单。
3. 定时任务会把 `data/meta.json`、`data/history.json` 提交回 `main`（提交信息带 `[skip ci]`，不会触发循环构建）。
4. 项目页自动设置 `BASE_PATH=/<repo>`；用户页自动置空，不需要手改。

> 踩过的坑：走 `actions/deploy-pages` 的 workflow 方案时，`configure-pages` 带 `enablement: true` 需要管理员级权限，`GITHUB_TOKEN` 会报 `Resource not accessible by integration`，站点永远 404。所以改成「发布到 `gh-pages` 分支」。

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
  "summary": "把长链推理做成开源权重，蒸馏小模型才是多数人的实际选择。",
  "tags": ["中文团队", "推理模型", "开源权重"],
  "host": "yes",
  "doclang": "中文",
  "notes": "满血版 671B，日常用 7B / 32B 蒸馏版更现实。",
  "alt": ["deepseek-v3"],
  "hubs": [
    { "k": "hf", "u": "https://huggingface.co/deepseek-ai/DeepSeek-R1" },
    { "k": "ms", "u": "https://modelscope.cn/models/deepseek-ai/DeepSeek-R1" }
  ]
}
```

| 字段 | 取值 | 说明 |
| --- | --- | --- |
| `type` | 上表 8 个类型 | 决定左侧导航 |
| `sub` | 该类型的二级分类 | 决定类型内的细筛 chips |
| `host` | `yes` / `partial` / `no` | 可自托管 / 部分 / 仅云端 |
| `doclang` | 中文 / 英文 / 双语 | 文档语言 |
| `alt` | `owner/repo` 数组 | 同类替代，构建时解析成内链 |
| `hubs` | `[{k,u}]` 数组 | 开源模型的权重入口（hf / ms） |

`data/meta.json` 是抓取产物、`data/history.json` 是每日 star 快照，都不要手改。

## 目录

```
awesome-ai/
├── data/                  # 14 个数据文件 + meta.json + history.json
├── site/templates/        # Jinja2：base / index / entry / stats / about / 404 / macros
├── assets/                # style.css、app.js、字体子集、像素图标
├── scripts/
│   ├── taxonomy.py        # 8 类型 + 二级分类的唯一事实源
│   ├── fetch_meta.py      # 抓 star / 最后提交 / 许可
│   ├── snapshot.py        # 每日 star 快照
│   ├── fetch_logos.py     # 抓项目 logo
│   └── build.py           # 生成 dist/
├── docs/                  # README 头图与截图
└── .github/workflows/     # 构建 + 每日抓取
```

## 参与

不接受直接改数据的 PR——数据要过抓取和人工核对。提名、纠错、报 stale 都走 Issue，规则见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可

- **代码**（`scripts/`、`assets/app.js`、模板）：MIT
- **内容与数据**（`data/`、生成的文本、站点文案）：CC0-1.0，随便用，不用署名
- **字体**：Fusion Pixel Font，SIL OFL 1.1，见 `assets/fonts/OFL.txt`

star 数是抓取值，不是实时值；star 不等于可用，请结合最后提交和「已知的坑」判断。

## 发布状态

- 仓库：<https://github.com/lawson2019/awesome-ai>
- 站点：<https://lawson2019.github.io/awesome-ai/>（已上线，push 到 `main` 即自动更新）
- 待办：仓库 Social preview 换成 `assets/og.png`

## 发布前要改的

1. 换仓库名或用户名时，全仓库搜 `lawson2019` 和 `awesome-ai` 同步替换。
2. 仓库 topics 建议：`awesome-list` `ai` `llm` `agents` `mcp` `chinese` `github-pages` `pixel-art`。
