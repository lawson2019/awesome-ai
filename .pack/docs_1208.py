#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path.cwd()
DATA = ROOT / "data"
ENTRY = '# 2026-12-08 · v0.17.1 · 每日收录（1661 → 1670）\n\n- **新增 10 条**：GitHub 7 条、HF 开放权重 3 条。GitHub：Magnitude（推理与训练 / 推理引擎）、Paradev（Agent / ADE / 工作台）、DSH Go（Agent / 移动端 Agent）、MemMachine（Agent / 记忆）、Treg（工具与协议 / 交互协议）、NVIDIA NemoClaw（Agent / Agent Harness）、Lumine 2（Agent / 垂直与办公 Agent）。HF：PaddleOCR-VL-1.8（模型 / 多模态模型）、Kandinsky ImageSR 2.0（生成媒体 / 图像生成）、FLUNG 8B（模型 / LLM）。\n- **移除 1 条**：`debpalash/VoiceStudio` 已 404，原条目为幽灵记录，连同 meta 中的仓库键一起删除；同名镜像 `VoiceStudio-Labs/VoiceStudio` 仅 258 star，未达收录门槛，未替换。\n- **补薄弱二级（归属口径）**：LLM 97 → 98、多模态模型 79 → 81、图像生成 70 → 71、推理引擎 28 → 29、ADE / 工作台 23 → 24、移动端 Agent 18 → 19、记忆 13 → 14、交互协议 11 → 12、Agent Harness 15 → 17、垂直与办公 Agent 43 → 44；另文档解析 41 → 42、端侧推理 33 → 34、编排架构 71 → 72、MCP 开发与生态 48 → 49。8 类型 / 43 二级 / 7 场景口径不变。\n- **分类口径**：Magnitude 是本地运行层，落「推理引擎」并双计「端侧推理」；Paradev 是创建 / 并行运行 / 检查编码 Agent 的工作台，主归「ADE / 工作台」、次归「编排架构」；DSH Go 是手机端 Harness 客户端，主归「移动端 Agent」、次归「Agent Harness」；MemMachine 只做记忆存储与召回，落「记忆」；Treg 是 Agent 工具路由，主归「交互协议」、次归「MCP 开发与生态」；NemoClaw 是沙箱运行外壳，落「Agent Harness」；Lumine 2 是游戏垂直 Agent，主归「垂直与办公 Agent」、次归「多模态模型」；PaddleOCR-VL-1.8 是文档解析 VLM，主归「多模态模型」、次归「文档解析」；Kandinsky ImageSR 2.0 输出增强图像，落「图像生成」；FLUNG 8B 是语言流基座，落「LLM」。\n- **许可与门槛提示**：Treg 是 Apache-2.0 加「不得转售托管服务」附加条款，GitHub 识别为 NOASSERTION；FLUNG 8B 是 CC BY-NC 4.0，只允许非商业研究；NemoClaw 的 main 分支是 v0 legacy 安装器，v1 Agent Configs 在 v1 分支；Lumine 2 只在 RTX 5090 / H100 上测过；以上均写进 notes，商用或生产部署前需重新核对。\n- **数据产物**：`data/meta.json` count 1661 → 1670、generated_at 2026-12-08；`README.md` 与 `site/templates/about.html` 的项目数口径同步为 1670；构建 `built 1670 entries -> dist/`，`entries.json` / `entries-lite.json` 的 version 0.17.1、count 1670、generated_at 2026-12-08。\n- **未收录**：`Infisical/infisical`、`superplanehq/superplane` 等偏通用基础设施 / 工作流，不作为 AI 索引主条目；`CohereLabs/cohere-transcribe-2.0` 仅 207 likes、10 次下载，未达门槛；`argmaxinc/whisperkit-coreml`、`unsloth/Qwen4-35B-A3B-GGUF`、`Comfy-Org/*` 等是已有模型的转换 / 打包页，不重复收录；`a2ui-project/a2ui`、`OpenHands/OpenHands` 等是现有条目的仓库迁移，本轮不新增重复条目。'

# 移除已 404 的幽灵条目
p = DATA / "media.json"
rows = json.loads(p.read_text(encoding="utf-8"))
rows = [e for e in rows if e.get("id") != "voicestudio"]
p.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

meta_path = DATA / "meta.json"
meta = json.loads(meta_path.read_text(encoding="utf-8"))
meta["repos"].pop("debpalash/VoiceStudio", None)
meta["count"] = len(meta["repos"])
meta["generated_at"] = "2026-12-08"
meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# 文案与版本
readme = ROOT / "README.md"
s = readme.read_text(encoding="utf-8")
readme.write_text(s.replace("1661", "1670").replace("1,661", "1,670"), encoding="utf-8")

about = ROOT / "site/templates/about.html"
s = about.read_text(encoding="utf-8")
about.write_text(s.replace("1661", "1670").replace("1,661", "1,670"), encoding="utf-8")

build = ROOT / "scripts/build.py"
s = build.read_text(encoding="utf-8")
build.write_text(s.replace('APP_VERSION = "0.17.0"', 'APP_VERSION = "0.17.1"'), encoding="utf-8")

changelog_path = ROOT / "docs/CHANGELOG.md"
s = changelog_path.read_text(encoding="utf-8")
if "2026-12-08 · v0.17.1" not in s[:200]:
    changelog_path.write_text(ENTRY + "\n" + s, encoding="utf-8")

print("docs done")
