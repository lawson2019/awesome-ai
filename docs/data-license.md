# 数据许可与二次分发说明

## 许可

`data/` 目录下的条目数据、生成的条目文本与站点文案，按 **CC0 1.0 Universal（Public Domain Dedication）** 释出，见仓库根目录 [`LICENSE-DATA`](../LICENSE-DATA)。你可以复制、修改、分发、用于任何用途（包括商用），**不需要署名**；代码（`scripts/`、`assets/app.js`、模板）另按 MIT 释出。

## 开放数据文件

站点构建后导出两份 JSON，可直接下载使用：

| 文件 | 内容 | 适用场景 |
| --- | --- | --- |
| `/data/entries.json` | 全量条目，含完整归属、权重入口、元数据等字段 | 做二次选型工具、数据集、对照分析 |
| `/data/entries-lite.json` | 精简字段版，只保留列表与筛选常用字段 | 前端轻量加载、清单页、摘要展示 |

两份文件顶层结构一致：

```json
{
  "version": "构建版本号",
  "generated_at": "生成时间（YYYY-MM-DD）",
  "count": 1618,
  "entries": [ … ]
}
```

## 字段含义

### 基础字段（源数据 `data/*.json`）

| 字段 | 含义 |
| --- | --- |
| `id` | 全站唯一标识，详情页 URL 的一段，kebab-case |
| `name` | 项目原名，未翻译 |
| `zh` | 一行中文说明，不超过 16 字，可能为空 |
| `repo` | 仓库路径 `owner/repo`；HF 条目为模型仓库路径 |
| `type` | 主类型（8 个类型之一） |
| `sub` | 主二级分类（43 个二级之一） |
| `scene` | 主场景（7 个场景之一） |
| `summary` | 人工撰写的摘要，40–60 字 |
| `notes` | 人工撰写的「已知的坑」，具体、可核验 |
| `tags` | 能力词标签数组，3–5 个 |
| `host` | `yes` 可自托管 / `partial` 部分自托管 / `no` 仅云端 |
| `doclang` | 项目文档语言：`中文` / `英文` / `双语` |
| `alt` | 同类替代的 `owner/repo` 数组 |
| `also` | 次归属：`types` / `subs` / `scenes`，受多归属上限约束 |
| `hubs` | 开源模型权重入口，`[{ "k": "hf"|"ms", "u": "链接" }]` |

### 导出快照字段（构建产物）

| 字段 | 含义 |
| --- | --- |
| `stars` | 抓取时点的 GitHub star 快照（HF 条目为 likes） |
| `updated` | 最后提交时间（模型类为权重版本时间） |
| `lic_norm` | 规范化后的许可名 |
| `fresh` | 最后提交是否在近 30 天内 |
| `trend` | 增速榜标记（快照不足时为空，显示「积累中」） |
| `hist_ref` | 是否被标注为「历史参考」（>365 天未提交或已归档） |
| `types` / `subs` / `scenes` | 构建期展开的完整归属列表，主分类置首 |

## 版本与更新频率

- 条目数据由维护者人工核对后合入 `data/*.json`；`meta.json`（star / 最后提交 / 许可）与 `history.json`（每日 star 快照）由脚本每日定时刷新。
- 导出 JSON 在每次站点构建时重新生成，`generated_at` 记录当次快照日期；条目增删、分类调整会反映在下一次构建产物里。
- 没有固定的条目收录时效承诺；数据更新节奏取决于维护者核对投入。

## 如何引用

CC0 不要求署名，但在二次发布时注明来源与快照时间是好习惯。可使用下面的引用模板：

```text
选型数据来自 awesome-ai（https://github.com/lawson2019/awesome-ai），
数据按 CC0-1.0 释出。快照生成于 <generated_at>；
其中 star / 点赞 / 下载量为抓取时点快照，非实时数值。
```

英文模板：

```text
Selection data from awesome-ai (https://github.com/lawson2019/awesome-ai),
released under CC0-1.0. Snapshot generated at <generated_at>;
star / like / download counts are capture-time snapshots, not live values.
```

## 使用提醒（重要）

- **不要把它当成 star 实时数据源**：`stars` 是抓取时点快照，之后 star 可增可减；需要实时指标请回原始仓库 / HF 页面取数。
- **HF likes 以抓取时点为准**：点赞可被取消，库里记录值与 HF API 当前实时值可能有差值，这是快照现象，不是数据错误。
- **不要拔高或改写结论**：二次分发时请保留摘要与「已知的坑」的原意；如果引用条目状态（如「生产可用」「已归档」），以详情页标注与最后提交时间为准。
- **数据不含账号、评分、收藏、评论与访问量**：站点本身不提供这些，二次产物也不应虚构此类指标。
