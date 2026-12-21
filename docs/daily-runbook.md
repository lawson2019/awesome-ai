# 每日 AI 项目收录 Runbook（智能体执行手册）

本文件给每天 09:00（北京时间）的「每日AI项目收录」定时任务使用，把已验证的流程与注意事项固化下来：每次从远端最新 `main` 出发，扫描 → 核验 → 入库 → 校验 → 构建 → 上线 → 核对，全程可复现。

## 0. 事实与红线

- 仓库 `https://github.com/lawson2019/awesome-ai`，站点 `https://lawson2019.github.io/awesome-ai/`；默认分支 `main`，push `main` 触发 `build-and-deploy`，发布到 `gh-pages` 分支。
- 基线与分类以远端 `main` 的 `data/meta.json`、`scripts/taxonomy.py` 为准，**不要在指令里写死数字**。
- 收录门槛：GitHub 仓库 star ≥ 1000；Hugging Face likes ≥ 300 或 downloads ≥ 30 万。例外只给明确有选型价值的项目，并在 `summary` 与 `CHANGELOG` 写明理由，不做静默放行。
- 宁缺毋滥，不凑数；优先补覆盖薄弱的二级 / 场景。过滤重复仓库、纯清单 / 教程、无代码或无模型页、明显停滞、与 AI 无关的项目。
- 构建失败不得 push；不伪造 star / likes / downloads / 许可 / 更新时间；报告里不出现 token、cookie。
- 不创建新的定时任务；不要回退 v15 的 Harness / ADE / 编排架构三分，不要回退 v15.2 的默认星数排序。
- 当前分类基线：8 类型 / 43 二级 / 7 场景；改分类必须同步 `scripts/taxonomy.py`、`data`、`README` 类型表、`site/templates/about.html`、`docs/CHANGELOG.md` 与 `scripts/sync_docs.py`，不留孤立标签。

## 1. 取最新代码（不要用本地旧快照）

```bash
git ls-remote https://github.com/lawson2019/awesome-ai.git refs/heads/main
rm -rf /tmp/awesome-ai-MMDD
git clone --depth 1 https://github.com/lawson2019/awesome-ai.git /tmp/awesome-ai-MMDD
cd /tmp/awesome-ai-MMDD
```

- `/home/user/Doubao/chats/38457097454811906/awesome-ai/` 可能是很久以前解压的旧快照（没有 `.git`，条目数停在旧值，比如 1627 条），**只能当参考，不能当基线、不能在里面构建或打包**。
- `/tmp` 在云主机重启后会清空；历史 tar、扫描脚本都不保证还在，每轮都要重新抓数据、重新打包。
- 开工和收尾都用 `git ls-remote` 核对 `main`：如果期间 `main` 被 CI 或其他人推进，把本轮改动重放到最新 `main` 再推送，不要强推。

## 2. 扫描（每天重新抓）

- GitHub Trending：`https://github.com/trending?since=daily` 与 `?since=weekly`（带 `spoken_language_code` 中文可选）。
- GitHub Search API（如配额 403，改用网页搜索 / Trending 兜底）：
  - 新仓库发现：`q=<keyword> created:>YYYY-MM-DD stars:>=1000`（关键词 LLM / agents / agent harness / RAG / MCP / coding agent / diffusion / speech / TTS / embedding / inference / evaluation / observability / AI safety，以及宽泛的 ai / llm / agent / mcp）。
  - 也可用 `https://api.github.com/search/repositories?q=...&sort=stars&order=desc&per_page=100`。
- Hugging Face：
  - `https://huggingface.co/api/models?sort=likes7d&direction=-1&limit=60`
  - `https://huggingface.co/api/models?sort=downloads&direction=-1&limit=60`
  - `https://huggingface.co/api/models?sort=trendingScore&direction=-1&limit=60`
- 官方发布、HN、厂商博客只能当线索，入库必须有真实 GitHub 仓库或 HF 模型页。

## 3. 去重与核验

- 先把候选 repo 与 `data/*.json` 现有 `repo` 全量比对；注意 GitHub 仓库与 HF 权重页是同一项目时不重复收录（例如 `0xShug0/audio.cpp` 与 `audio-cpp/audio.cpp-gguf`）。
- GitHub 仓库核验（不耗 API 配额）：
  - star：抓 `https://github.com/<owner>/<repo>` HTML 里的 `"stargazerCount":数字`；
  - 最后提交：读 `https://github.com/<owner>/<repo>/commits/<branch>.atom` 的 `<updated>`（默认分支可从 HTML 或 `https://api.github.com/repos/<repo>` 取）；
  - 许可：`https://img.shields.io/github/license/<owner>/<repo>.json` 的 `message`（或 GitHub API `license.spdx_id`），拿不到时看仓库 LICENSE 文件，不要猜；
  - 功能与介绍：抓 raw README / 页面，`summary` 写 150–250 字客观介绍（定位、核心能力、使用场景），只写可核验事实。
  - 批量：`python3 scripts/verify_batch.py candidates.json out.json`。
- Hugging Face 模型：
  - `https://huggingface.co/api/models/<id>`：`likes`、`downloads`、`lastModified`、`tags` 里的 `license:xxx`；
  - gated 401/403/404 可回退 `https://huggingface.co/api/datasets/<id>` 判断是否数据集；
  - 模型卡：`https://huggingface.co/<id>/raw/main/README.md`。
- 门槛不达标但确有选型价值的例外：在 `summary` 中写明「例外收录：…」及理由，`CHANGELOG` 同样记录；长期不达标按普通规则复核是否移出。

## 4. 写入数据与文档

- 条目 JSON 格式：读同文件里已有条目，`json.dumps(list, ensure_ascii=False, indent=1)` 写回；字段顺序一般为 `id, name, zh, repo, [source:"hf"], type, sub, summary, tags, host, doclang, alt, [hubs], scene, [also]`。
- `summary` 必须为 150–250 字中文介绍，客观说明定位、核心能力与使用场景；许可、部署形态、文档语言等硬信息放规格字段，不写避坑提示或局限清单。`notes` 字段已彻底移除，`validate_data.py` 会拒绝 `notes` 并检查摘要长度。
- HF 条目必须带 `"source": "hf"`；`alt` 只能是库内已有 repo；`host` ∈ `yes|partial|no`；多归属上限：类型 ≤3、二级 ≤3、场景 ≤2。
- 建议写一个一次性 `add_MMDD.py`：按文件映射（browser / infra / devtools / skills / mcp / agents / training / eval / models / media / rag / …）追加；写完立刻 `validate_data.py`。
- 同步 `data/meta.json`：
  - 新 GitHub 条目：`{"repo": "...", "stars": 1234, "updated": "YYYY-MM-DD", "license": "MIT"}`，必须是当轮抓到的真实值；
  - 新 HF 条目：`{"repo": "...", "source": "hf", "kind": "model", "likes": 123, "downloads": 456, "updated": "YYYY-MM-DD", "license": "apache-2.0", "error": null}`；
  - `count` 改成最新条目数，`generated_at` 改当天；`validate_data.py` 会校验 `count == meta.repos 数 == 条目数`、无幽灵记录。
- 现有条目刷新（如项目大版本更新、仓库迁移 301）：只改该条目字段 / repo 键 / 元数据键，不新增重复条目，并在 `CHANGELOG` 记一笔。
- 文档同步（每轮都要）：
  - `docs/CHANGELOG.md` 顶部追加当天 `# YYYY-MM-DD · vX.Y.Z · 每日收录（旧 → 新）` 小节：新增、分类口径、现有条目调整、数据口径、许可与门槛提示、未收录（代表性项 + 原因）、数据产物；
  - `scripts/build.py` 顶部 `APP_VERSION` 加 0.0.1；
  - 运行 `python3 scripts/sync_docs.py`，自动同步 README 与 about 页的条目数、类型 / 二级 / 场景个数与场景表归属数；再 `python3 scripts/sync_docs.py --check` 应通过。

## 5. 校验与构建

```bash
python3 scripts/validate_data.py          # 必须 OK N entries, N meta repos
python3 scripts/sync_docs.py --check      # 文档计数必须与 data 一致
BASE_PATH=/awesome-ai SITE_URL=https://lawson2019.github.io python3 scripts/build.py
```

- `validate_data.py` 还会打印类型 / 二级 / 场景归属数，直接抄进 CHANGELOG 的数据口径段。
- `build.py` 必须输出 `built N entries -> dist/ (...)`；构建失败不得 push。
- 想先确认新条目元数据：`python3 scripts/fetch_meta_inc.py`（只补缺失 GitHub）、`python3 scripts/fetch_hf.py --incremental`（只补缺失 HF）；CI 每天 03:00 会全量刷新。

## 6. 推送到 main 并触发部署（云端无 git 凭据时）

云端 VM 没有 git push 权限（`gh auth status` 未登录，环境里的 `GITHUB_TOKEN` 是空值），走已验证的「源码包 + 一次性 workflow + 连接器触发」路径。操作 GitHub 前必须先读 `.skills/github-remote/SKILL.md` 并 `tool_search` 取连接器工具；连接器没有删除分支的工具，残留分支无害。

1. 从**仓库根目录**打包（tar 条目必须是 `./README.md` 等，不能从父目录打包），排除 `.git` / `dist` / `.cache`：
   ```bash
   cd /tmp/awesome-ai-MMDD
   tar --exclude=.git --exclude=dist --exclude=.cache -czf /tmp/awesome-ai-src-MMDD.tar.gz .
   ```
2. 调 `FileBatchUpload` 上传 tar，拿到 CDN URL（形如 `https://aka.doubaocdn.com/s/xxxx`）。
3. 选一个临时分支：`git ls-remote origin | grep apply-` 找现成的 `apply-*` 分支（如 `apply-1216`）复用；没有就用连接器 `create_branch` 从 `main` 建 `apply-MMDD`。
4. 用连接器 `create_or_update_file` 在该分支新建 `.github/workflows/apply-MMDD.yml`；提交到该分支会触发分支上的这个 workflow（若同名文件已存在先 `get_file_contents` 取 sha 再更新）：
   ```yaml
   name: apply-MMDD

   on:
     push:
       branches: [apply-1216]   # 改成实际使用的临时分支
     workflow_dispatch:

   permissions:
     contents: write

   jobs:
     apply:
       runs-on: ubuntu-latest
       steps:
         - name: Checkout main
           uses: actions/checkout@v4
           with:
             ref: main
             fetch-depth: 0

         - name: Apply source package
           run: |
             set -eu
             git config user.name "awesome-ai-bot"
             git config user.email "actions@users.noreply.github.com"
             curl -fsSL --retry 4 --retry-delay 3 -o /tmp/src.tgz "<CDN_URL>"
             ls -lh /tmp/src.tgz
             tar -xzf /tmp/src.tgz -C .
             python3 -c "import json;m=json.load(open('data/meta.json'));print('meta count',m['count'],m['generated_at'])"
             git add -A
             git diff --cached --stat | tail -6
             git commit -q -m "feat: daily AI picks YYYY-MM-DD (旧 -> 新, vX.Y.Z)"
             git push origin HEAD:main
   ```
   注意：workflow 里 `ref: main` 取的是触发时刻的 `main`；若此时 `main` 已被推进，tar 包与 `main` 有冲突时 workflow 会失败，需要在新 `main` 上重打 tar 重来。
5. 该 workflow 用 `GITHUB_TOKEN` 推送，**不会触发** `deploy.yml`。再用连接器更新 `main` 上的 `.build-trigger`（`get_file_contents` 取 sha → `create_or_update_file`，内容写触发时间如 `2026-12-18T09:15:00+08:00`），触发正式 `build-and-deploy`；记下这个触发提交 SHA。
6. 等 `build-and-deploy` 跑完、`gh-pages` 出现 `deploy: <触发 SHA 前 7 位>` 提交。
7. 清理：用连接器在该临时分支上 `delete_file` 删除 `.github/workflows/apply-MMDD.yml`（可顺手删 `ingest` 类临时文件）；临时分支无法删除可保留。

## 7. 线上核对

- `curl -s https://lawson2019.github.io/awesome-ai/data/entries.json`：`version` = 新版本、`count` = 新总数、`generated_at` = 当天；当天新增的 id 全部在列。`entries-lite.json` 同步一致。
- `https://lawson2019.github.io/awesome-ai/about/`：about 页条目数与 `sync_docs.py` / `data/meta.json` 一致。
- 抽查几条新条目详情页 `entry/<id>/` 200；Pages CDN 偶发 503 / 超时，重试 2–3 次再判定。
- `git ls-remote https://github.com/lawson2019/awesome-ai.git refs/heads/gh-pages` 的最新提交应为 `deploy: <SHA>`；`main` 最新提交若是 `chore: 每日 star 快照 [skip ci]`，其 `data/meta.json` 的 `count` 应与线上一致。
- 线上核对通过后再给用户发日报（新增清单 + 调整 + 计数 + 构建 / 部署 / 线上结果）。

## 8. 每日汇报模板

- 新增了哪些项目：名称 + repo + 分类（类型 / 二级 · 场景）+ 一句话理由。
- 调整了哪些现有条目 / 分类标签，为什么。
- 数据总数、类型 / 二级 / 场景计数变化。
- 构建与 push / 部署结果：数据提交 SHA、部署触发 SHA、gh-pages SHA、线上核对结果；失败时明确失败步骤与下一步。
- 未收录里值得记录的项目与原因；若当天 0 条，明确说 0 条并说明扫描范围。