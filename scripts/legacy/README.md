# scripts/legacy — 历史迁移脚本（仅存档参考）

本目录下的 `migrate_v*.py` 是各版本迭代时一次性使用的数据迁移脚本，
用于把旧版 data/ 条目转换成当时的分类体系。

- **不再参与构建或抓取流程**：`build.py` / `fetch_meta.py` / `fetch_hf.py` /
  `snapshot.py` / `validate_data.py` 都不引用本目录。
- **不要重复执行**：这些脚本面向当时的存量数据，重跑可能覆盖人工修订。
- 保留在这里只是为了回溯历史分类口径与迁移思路；新的归类调整请直接改
  `data/*.json` 与 `scripts/taxonomy.py`。

| 脚本 | 用途 |
| --- | --- |
| migrate_v2.py | v2 初始字段 / hubs 回填 |
| migrate_v3.py | 旧类目名归一 |
| migrate_v4.py | 浏览器 / 电脑操作拆分 |
| migrate_v5.py | 类型合并 |
| migrate_v12.py | HF 数据集条目归类 |
| migrate_v13.py | 安全 / 服务化二级拆分 |
| migrate_v15.py | Agent 编排 / Harness / ADE 拆分 |
