# 部署说明

- 完整流程、版本号与约定见 [`docs/deploy.md`](deploy.md)；每日收录智能体的操作手册见 [`docs/daily-runbook.md`](daily-runbook.md)。
- 站点由 `.github/workflows/deploy.yml` 构建：抓 star → 抓 HF → 快照 → logo → build → 发布到 `gh-pages` 分支。
- 每天 03:00（北京时间）定时全量刷新 GitHub star、HF 指标并写快照；push `main` 也触发构建（只刷新 HF / 快照，不跑全量 GitHub 抓取）。
- 发布顺序是「先发布、再回写快照」，回写失败不影响站点更新。