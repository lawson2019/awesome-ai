# 部署说明

站点是纯静态产物，由 `.github/workflows/deploy.yml` 在每次 push `main` 后重建并发布。

## 流程

1. `fetch_meta.py` / `fetch_hf.py` / `snapshot.py` / `fetch_logos.py` 刷新数据（全部 `continue-on-error`，失败不影响发布）。
2. `scripts/build.py` 生成 `dist/`（纯静态 HTML + 一份 JSON 索引，无前端框架、无打包器）。
3. 构建期把本仓库真实 star 数写进产物页头（取不到就保持「STAR」文案，不伪造）。
4. 发布：拉下 `gh-pages` 历史、换成新 `dist/` 内容、普通 push（不用 force，`gh-pages` 会拦非快进）。

## 版本号

站点与数据版本统一由 `scripts/build.py` 顶部的 `APP_VERSION` 控制（当前 `0.17.0`）：
`data/entries.json`、`data/entries-lite.json` 的 `version` 字段，以及页脚右下角的 `v0.17.0` 都读这一个值。改版本只改这一处。

## 约定

- 不要用 `GITHUB_TOKEN` 推送 `.github/workflows/*`：它只有 `contents: write`，没有 workflow 权限，`git push` 会被拒。
- 用 `GITHUB_TOKEN` 做出的提交**不会触发**新的 workflow 运行（防递归），源码落地后需要一次人类推送或手动 dispatch 才会重建。
- 仅改 `.github/workflows/*` 的提交（例如新增一次性 apply-pack workflow）目前实测不会触发任何运行，内容落地请直接把一次性步骤挂进 `deploy.yml`，再用一条非 workflow 文件（如本文件）的普通提交触发构建。
- 不要往 `gh-pages` 手动提交：下次构建会整体覆盖。
- 本地预览：`BASE_PATH= SITE_URL=http://localhost:8897 python3 scripts/build.py`，再 `python3 -m http.server 8897 --directory dist`。
- 上线后自查：`curl -s https://lawson2019.github.io/awesome-ai/ -o /tmp/live.html -w '%{size_download}\n'`，首页应约 26 万字节，并含 `og:image`。
- 产物校验：`curl -s "https://raw.githubusercontent.com/lawson2019/awesome-ai/gh-pages/stats/index.html" | wc -c`。
- 数据版本自查：`curl -s "https://lawson2019.github.io/awesome-ai/data/entries.json" | head -c 120`，应看到 `"version": "0.17.0"` 与当前 `count`。
