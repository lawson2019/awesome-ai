# 部署说明

站点是纯静态产物，由 `.github/workflows/deploy.yml` 在每次 push `main` 后重建并发布；每天 09:00 的「每日 AI 项目收录」智能体流程见 [`docs/daily-runbook.md`](daily-runbook.md)。

## 流程

1. `fetch_meta.py` / `fetch_hf.py` / `snapshot.py` / `fetch_logos.py` 刷新数据（全部 `continue-on-error`，失败不影响发布）。
   - `fetch_meta.py`：只在 `schedule` 与 `workflow_dispatch` 跑，16 并发（`META_WORKERS` 可调）全量刷新 GitHub star / 最后提交 / 许可，超时 18 分钟；单个仓库失败沿用上一次有效记录，不写空。
   - `fetch_hf.py`：每次运行都全量刷新 HF 条目的 likes / downloads / 许可（133 条约 10 秒）；失败沿用旧值。`--incremental` 只补缺失。
   - `snapshot.py`：按 `meta.generated_at`（北京时间日期）写 `data/history.json` 当天快照。
   - 日期统一按北京时间（`today_cn()`），UTC 跑批不会把 `generated_at` 写慢一天。
2. `scripts/build.py` 生成 `dist/`（纯静态 HTML + 一份 JSON 索引，无前端框架、无打包器）。
3. 构建期把本仓库真实 star 数写进产物页头（取不到就保持「STAR」文案，不伪造）。
4. 回写 `data/meta.json` 与 `data/history.json`：先把生成好的文件备份到 `/tmp`，`git fetch origin main && git reset --hard origin/main` 后把新数据覆盖回来再 commit + push（最多试 3 次）；这样并发期间 `main` 被推进也不会因 rebase 冲突丢失快照。失败不影响发布。
5. 发布：拉下 `gh-pages` 历史、换成新 `dist/` 内容、普通 push（不用 force，`gh-pages` 会拦非快进）。

## 定时节奏

- `schedule: cron "0 19 * * *"` = 每天 **03:00（北京时间）** 全量刷新 star 并写快照，`workflow_dispatch` 也可手动触发；选这个时间是为了避开 09:00「每日 AI 项目收录」任务对 `main` 的写入，避免 `git push` 撞车。
- push `main` 的部署只刷新 HF、写快照和重建站点，不跑全量 GitHub 抓取（1640 个仓库约 5 分钟，没必要每次 push 都跑）。

## 版本号

站点与数据版本统一由 `scripts/build.py` 顶部的 `APP_VERSION` 控制（以该常量为准，当前已是 `0.17.10`）：
`data/entries.json`、`data/entries-lite.json` 的 `version` 字段，以及页脚右下角的版本号都读这一个值。每天收录时把 `APP_VERSION` 加 0.0.1；README 与 about 页的计数不用手改，跑 `python3 scripts/sync_docs.py` 同步。

## 约定

- 不要用 `GITHUB_TOKEN` 推送 `.github/workflows/*`：它只有 `contents: write`，没有 workflow 权限，`git push` 会被拒（2026-12-17 实测：一次性 apply workflow 推送含 `deploy.yml` 的改动被拒，需把 workflow 文件改动改走 GitHub 连接器提交）。
- 用 `GITHUB_TOKEN` 做出的提交**不会触发**新的 workflow 运行（防递归），源码落地后需要一次人类推送或手动 dispatch 才会重建。
- 只改 `.github/workflows/*` 的提交（连接器提交）2026-12-17 实测 **会** 触发 `build-and-deploy`（#113 由 `ci: speed up...` 触发并成功发布）；但不要依赖这一点——临时 apply workflow 的提交在另一分支，仍要用 `.build-trigger` 或普通文件提交确保构建被触发。
- 不要往 `gh-pages` 手动提交：下次构建会整体覆盖。
- 本地预览：`BASE_PATH= SITE_URL=http://localhost:8897 python3 scripts/build.py`，再 `python3 -m http.server 8897 --directory dist`。
- 上线后自查：`curl -s https://lawson2019.github.io/awesome-ai/ -o /tmp/live.html -w '%{size_download}\n'`，首页应约 26 万字节，并含 `og:image`。
- 产物校验：`curl -s "https://raw.githubusercontent.com/lawson2019/awesome-ai/gh-pages/stats/index.html" | wc -c`。
- 数据版本自查：`curl -s "https://lawson2019.github.io/awesome-ai/data/entries.json" | head -c 120`，应看到 `"version"` 等于 `scripts/build.py` 当前 `APP_VERSION`，且 `count` 为当前条目数。
