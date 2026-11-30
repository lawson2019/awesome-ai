# awesome-ai

**中文优先的 AI 开源索引。** 不从「有哪些」开始，从「该用哪个」开始。

覆盖模型、Agent、MCP、Skill、推理部署、RAG、训练微调、评测观测、多模态、清单十个类别，共 **104 条**，每条都带真实抓取的 star / 最后提交 / 许可，以及人工写的「已知的坑」。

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

结论很直接：

- **MCP 单类目已经饱和**，98.7k 的头部是单人日更做出来的，正面打没有意义。
- **通用清单停更**，star 还在，信息已经过期。
- **中文 × 跨类目 × 带维护状态** 这一格是空的。

所以这里不做「大而全的链接仓库」，做三件别人没做的事：

1. **按场景导航**：写代码、搭 Agent、接工具、跑模型、做检索、学方法。带着问题来，不是来逛的。
2. **五个维度可筛**：类型 / Tier / 是否可自托管 / 活跃度 / 文档语言。每一条都能点开看为什么在这个 Tier。
3. **写清楚坑**：许可、最后提交、已知限制都在卡片和详情页上，不用点进仓库才发现半年没更新。

## 功能

- **场景 + 类型双导航**：左侧栏一键切场景，类型可叠加，计数实时更新。
- **五维筛选 + 全文搜索**：搜索命中名称、中文名、摘要、标签；`/` 聚焦搜索框，`Esc` 清空。
- **状态写进 URL**：`?type=MCP&tier=S&sort=stars` 可以直接分享，刷新不丢筛选。
- **详情页**：SPEC 表（star / 最后提交 / 许可 / 部署 / 文档语言 / 仓库）、已知的坑、同类替代、同场景其他选择。
- **数据面板**：类型、许可、Tier、场景分布与 star TOP 12，口径写在页面底部。
- **开放数据**：全量条目导出为 [`/data/entries.json`](https://lawson2019.github.io/awesome-ai/data/entries.json)，随便拿去用。
- **像素风 UI**：Fusion Pixel 12px 字体（SIL OFL 1.1），32px 网格、硬阴影、CRT 扫描线，零圆角。

## 本地跑

只需要 Python 3.10+ 和 Jinja2，没有 npm、没有构建链。

```bash
pip install -r requirements.txt

# 1) 抓元数据（star / 最后提交 / 许可），有 GITHUB_TOKEN 更稳
python scripts/fetch_meta.py

# 2) 生成静态站到 dist/
python scripts/build.py

# 3) 本地预览
python -m http.server 8000 --directory dist
```

`fetch_meta.py` 走的是仓库公开页面 + commits atom feed + shields.io，不依赖 REST API 配额；104 个仓库约 100 秒跑完，失败会保留旧值。

## 部署到 GitHub Pages

仓库已带 [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml)：push 到 `main` 后由 Actions 构建，再把 `dist/` 发布到 `gh-pages` 分支，Pages 从该分支取站点。

1. 首次部署：`gh-pages` 分支一出现，GitHub 会自动开通 Pages 并从该分支发布，**不需要手动改 Settings**。
2. 之后每次 push 到 `main` 自动构建部署；每周一 02:00 UTC 定时重抓 star。
3. 项目页会自动设置 `BASE_PATH=/<repo>`；用户页（`<user>.github.io`）自动置空，不需要手改。

> 踩过的坑：走 `actions/deploy-pages` 的 workflow 方案时，`configure-pages` 带 `enablement: true` 需要管理员级权限，`GITHUB_TOKEN` 会报 `Resource not accessible by integration`，站点永远 404。所以这里改成「发布到 `gh-pages` 分支」。

想换域名，改 `SITE_URL` 环境变量即可（canonical / og:url 会跟着变）。

## 数据结构

一条记录长这样（`data/*.json`）：

```json
{
  "id": "vllm",
  "name": "vLLM",
  "zh": "高吞吐推理引擎",
  "repo": "vllm-project/vllm",
  "type": "推理部署",
  "scene": "跑模型",
  "tier": "S",
  "summary": "生产环境默认选择，PagedAttention 把吞吐拉满，OpenAI 兼容接口开箱可用。",
  "tags": ["推理", "GPU", "高吞吐"],
  "host": "yes",
  "doclang": "英文",
  "notes": "新模型支持常滞后发布几天，急着上线要跟主干。",
  "alt": ["sgl-project/sglang"]
}
```

| 字段 | 取值 | 说明 |
| --- | --- | --- |
| `type` | 模型 / Agent / MCP / Skill / 推理部署 / 检索增强 / 训练微调 / 评测观测 / 多模态 / 清单 | 十个类目，决定侧栏归类 |
| `scene` | 写代码 / 搭 Agent / 接工具 / 跑模型 / 做检索 / 学方法 | 六个场景，决定首屏导航 |
| `tier` | `S` / `A` / `watch` / `archive` | 人工判断，定义见 [CONTRIBUTING](CONTRIBUTING.md) |
| `host` | `yes` / `partial` / `no` | 可自托管 / 部分 / 仅云端 |
| `doclang` | 中文 / 英文 / 双语 | 文档语言 |
| `alt` | `owner/repo` 数组 | 同类替代，构建时解析成内链 |

`data/meta.json` 是抓取产物，不要手改。构建时会用 `generated_at` 计算每条记录的 `age`（距最后提交的天数），活跃度筛选和排序都靠它。

## 目录

```
awesome-ai/
├── data/                  # 10 个类目文件 + meta.json（抓取结果）
├── site/templates/        # Jinja2 模板：base / index / entry / stats / about / 404 / macros
├── assets/                # style.css、app.js、字体子集、像素图标
├── scripts/
│   ├── fetch_meta.py      # 抓 star / 最后提交 / 许可
│   └── build.py           # 生成 dist/
├── docs/                  # README 用的截图
└── .github/workflows/     # Pages 部署 + 每周抓取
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
