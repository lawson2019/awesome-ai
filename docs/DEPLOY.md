# 部署说明

- 站点由 `.github/workflows/deploy.yml` 构建：抓 star → 快照 → logo → build → 发布到 `gh-pages` 分支。
- 发布顺序是「先发布、再回写快照」，回写失败不影响站点更新。
- 每日 09:00（北京时间）自动跑一次。
