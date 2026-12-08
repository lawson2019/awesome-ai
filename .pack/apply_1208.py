#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path.cwd()
DATA = ROOT / "data"

NEW = {
 "infra.json": [
  {
   "id": "magnitude",
   "name": "Magnitude",
   "zh": "跨 GPU / 内存 / SSD 的本地推理引擎",
   "repo": "magnitudedev/magnitude",
   "type": "推理与训练",
   "sub": "推理引擎",
   "summary": "开源本地推理引擎：把 MoE 专家分层放在 GPU 显存、系统内存和 NVMe SSD，按需预取，让 Mac / Windows / Linux 的普通机器跑起超出显存的大模型；提供桌面端、CLI 与 Docker，并可一键接 Pi、OpenCode、Codex 等 Agent。",
   "tags": ["本地推理", "MoE", "SSD 分层", "GGUF", "跨平台"],
   "host": "yes",
   "doclang": "英文",
   "notes": "只支持受支持的 GGUF 模型家族，不是任意 HF 权重直接跑；激活专家至少要放得进显存，SSD 读取速度决定溢出层速度；桌面端 / CLI / Docker 三种形态，服务器无 GUI 用 CLI；对不支持家族要等适配。",
   "alt": ["ollama/ollama", "ggml-org/llama.cpp"],
   "also": {"subs": [["推理与训练", "端侧推理"]]},
   "scene": "模型与部署",
  },
 ],
 "agents.json": [
  {
   "id": "paradev",
   "name": "Paradev",
   "zh": "并行编码 Agent 工作台",
   "repo": "ParadevAI/Paradev",
   "type": "Agent",
   "sub": "ADE / 工作台",
   "summary": "开源的编码 Agent 工作台：每个任务独立 worktree / 分支 / 终端，可并行跑 Claude Code、Codex 等 CLI Agent，支持本地、云端和手机端查看进度、审 diff、合并 PR；自带 CLI、SDK 与 MCP server。",
   "tags": ["编码 Agent", "并行 worktree", "ADE", "MCP", "移动端"],
   "host": "partial",
   "doclang": "英文",
   "notes": "macOS 稳定，Linux 只有实验性 AppImage，Windows 尚未支持；本地工作区免费，但云端工作区、移动端和自动化属于付费计划；Agent 状态上报因 CLI 而异，部分只能报完成不能报等待输入。",
   "alt": ["stablyai/orca"],
   "also": {"subs": [["Agent", "编排架构"]]},
   "scene": "编程开发",
  },
  {
   "id": "dsh-go",
   "name": "DSH Go",
   "zh": "DeepSeek Harness 手机客户端",
   "repo": "ccch1mneyyy/dsh-Go",
   "type": "Agent",
   "sub": "移动端 Agent",
   "summary": "把 DeepSeek Harness 装进 Android 手机的第三方客户端：内置 Ubuntu / Node / DSH 环境，免 Root、免 Termux，可本机跑 Agent，也可远程连电脑；支持聊天、图片、语音输入、工具审批和手机屏幕操控。",
   "tags": ["DeepSeek Harness", "Android", "本地运行", "手机操控", "第三方"],
   "host": "yes",
   "doclang": "双语",
   "notes": "非官方项目；Android 8+，只提供 APK 侧载，iOS 没有公开安装包，鸿蒙仍在推进；本机环境约占 1GB，手机操控要无障碍 / Shizuku 权限，模型请求仍按你的 API 账户计费，敏感操作不要开免确认。",
   "alt": ["deepseek-ai/deepseek-harness", "helloHub1212/dsh-windows-mcp"],
   "also": {"subs": [["Agent", "Agent Harness"]]},
   "scene": "编程开发",
  },
  {
   "id": "memmachine",
   "name": "MemMachine",
   "zh": "Agent 长期记忆层",
   "repo": "MemMachine/MemMachine",
   "type": "Agent",
   "sub": "记忆",
   "summary": "面向 Agent 的开源长期记忆层：把工作记忆、情节记忆和用户画像分开存储，情节记忆走图数据库、画像走 SQL，提供 Python / TypeScript SDK、REST API 和 MCP server，可接 LangChain、LangGraph、CrewAI、Dify 等。",
   "tags": ["长期记忆", "情节记忆", "Neo4j", "MCP", "多框架"],
   "host": "yes",
   "doclang": "英文",
   "notes": "不是 pip 装完就能用的库，要先起 MemMachine Server 并准备 Neo4j / SQL，执行 schema prepare；记忆抽取和召回质量依赖配置与模型，跨会话不等于自动理解；自托管要自己管图数据库和备份。",
   "alt": ["mem0ai/mem0", "tigerless-labs/agent-memory"],
   "scene": "编程开发",
  },
  {
   "id": "nemoclaw",
   "name": "NVIDIA NemoClaw",
   "zh": "沙箱化 Agent 部署栈",
   "repo": "NVIDIA/NemoClaw",
   "type": "Agent",
   "sub": "Agent Harness",
   "summary": "NVIDIA 的 Agent 沙箱部署栈：用一份 YAML 描述 Agent、模型、工具和网络策略，通过 plan/apply 在 NVIDIA OpenShell 沙箱里运行 OpenClaw、Hermes、LangChain Deep Agents，支持托管推理、MCP、挂载存储和 Kubernetes/OpenShift。",
   "tags": ["Agent 沙箱", "OpenShell", "YAML 部署", "Kubernetes", "NVIDIA"],
   "host": "yes",
   "doclang": "英文",
   "notes": "main 分支现在是 v0 的 legacy 安装器，v1 的 Agent Configs 在 v1 分支 / 文档，别照着 main README 装错；需要 OpenShell 与容器 / 集群环境，Windows ARM64 只能走 WSL2 源码安装；支持的 Agent 与平台组合有限，先看 limits 再选型。",
   "scene": "模型与部署",
  },
  {
   "id": "lumine2",
   "name": "Lumine 2",
   "zh": "通关 3A 游戏的通用 Agent",
   "repo": "LumineResearch/Lumine2",
   "type": "Agent",
   "sub": "垂直与办公 Agent",
   "summary": "开源通用游戏 Agent：看 720p 屏幕、以 5Hz 观察、30Hz 输出键鼠动作，基于 Qwen3.5-9B 和 SASH 双时间尺度记忆，能在单张 RTX 5090 上与游戏同跑，官方称可零样本通关未见过的主流 3A 游戏。",
   "tags": ["游戏 Agent", "Qwen3.5-9B", "实时推理", "键鼠控制", "SASH"],
   "host": "yes",
   "doclang": "双语",
   "notes": "目前只在 RTX 5090 和 H100 上测过，峰值约 14.1GB 显存；服务端 Linux/WSL2，客户端 Windows，会发送真实 OS 级键鼠输入，可能影响游戏窗口外；务必在专用机器 / 虚拟机运行并人工监督，Ctrl+F12 可急停。",
   "alt": ["Qwen/Qwen3.5-9B", "OpenInterpreter/open-interpreter"],
   "also": {"types": ["模型"], "subs": [["模型", "多模态模型"]]},
   "scene": "工作与生活",
  },
 ],
 "skills.json": [
  {
   "id": "treg",
   "name": "Treg",
   "zh": "Agent 工具路由与注册表",
   "repo": "superdesigndev/treg",
   "type": "工具与协议",
   "sub": "交互协议",
   "summary": "把「工具」做成 OpenRouter 式统一入口：一个 base URL、一个 token 就能让 Agent 搜索并调用数千个第三方接口（SEO、社交、抓取、图像/视频生成等），也支持团队把自己的 key、CLI 和 SKILL.md 注册成工具，凭据留在服务端。",
   "tags": ["工具路由", "MCP", "OpenRouter for tools", "自托管", "按次计费"],
   "host": "yes",
   "doclang": "英文",
   "notes": "Hosted 服务按调用计费，自托管要自己接支付 / 配额；许可是 Apache-2.0 加「不得转售托管服务」附加条款，商用前要读；目录里的接口质量与价格由各 provider 决定，敏感操作仍要自己做权限与审计。",
   "alt": ["modelcontextprotocol/servers", "mcp-use/mcp-use"],
   "also": {"subs": [["工具与协议", "MCP 开发与生态"]]},
   "scene": "数据与自动化",
  },
 ],
 "models.json": [
  {
   "id": "paddleocr-vl-1-8",
   "name": "PaddleOCR-VL-1.8",
   "zh": "0.9B 文档解析 VLM",
   "repo": "PaddlePaddle/PaddleOCR-VL-1.8",
   "source": "hf",
   "type": "模型",
   "sub": "多模态模型",
   "summary": "PaddleOCR-VL 系列的 1.8 版：0.9B 识别模型配新的 PP-DocLayoutV4 版面模型，支持四边形框、页面几何矫正和阅读顺序，官方称 OmniDocBench v1.6 97.44 分，单张 A100 约 4.34 页/秒，覆盖 17 种语言和少数民族文字。",
   "tags": ["文档解析", "OCR", "0.9B", "PP-DocLayoutV4", "Apache-2.0"],
   "host": "yes",
   "doclang": "双语",
   "notes": "官方 Docker 示例按 Linux x86-64 + NVIDIA GPU + A100 80GB 测试，消费级显卡要自己压 batch / 分辨率；图表和印章默认关闭，只保留为图片，要额外任务提示；超长 PDF 仍需分页，版面模型和识别模型要一起部署。",
   "alt": ["deepseek-ai/DeepSeek-OCR", "docling-project/docling"],
   "also": {"types": ["检索与知识"], "subs": [["检索与知识", "文档解析"]]},
   "scene": "数据与自动化",
  },
  {
   "id": "flung-8b",
   "name": "FLUNG 8B",
   "zh": "并行解码的语言流模型",
   "repo": "black-forest-labs/flung-8b",
   "source": "hf",
   "type": "模型",
   "sub": "LLM",
   "summary": "Black Forest Labs 的语言流模型：把 FLUX 的 flow matching 用到文本，一次草拟 128 个 token 并行去噪，默认每轮前向约 4.8 个 token、32 步可到 6.5 个；7.9B 参数（含嵌入 9.0B），单 GPU 可跑。",
   "tags": ["语言流模型", "并行解码", "7.9B", "FLUX", "CC-BY-NC"],
   "host": "yes",
   "doclang": "英文",
   "notes": "CC BY-NC 4.0，只允许非商业研究，不能直接进生产；默认 64 步 / 128-token 块，32 步 early-stop 是速度 / 质量折中；要 trust_remote_code=True，Transformers 4.57.6 测试，其他版本可能不兼容；和自回归模型比的是不同解码范式，别直接按 tokens/s 对比。",
   "alt": ["black-forest-labs/FLUX.1-dev"],
   "scene": "模型与部署",
  },
 ],
 "media.json": [
  {
   "id": "kandinsky-imagesr-2-0",
   "name": "Kandinsky ImageSR 2.0",
   "zh": "原生分辨率图像超分",
   "repo": "kandinskylab/Kandinsky-ImageSR-2.0",
   "source": "hf",
   "type": "生成媒体",
   "sub": "图像生成",
   "summary": "Kandinsky 的图像超分模型：支持 ×1 原生细节增强和 ×2/×4 放大，BF16 transformer 带零文本条件和 26 步视觉调制，创意强度 0–8 可调；MIT 许可，Diffusers 管线可直接跑。",
   "tags": ["图像超分", "×4 放大", "Diffusers", "MIT", "细节增强"],
   "host": "yes",
   "doclang": "英文",
   "notes": "×4 编译运行峰值约 9.35 GiB 显存，transformer 权重 7.39 GiB；creative 越高越会补细节，但也更容易改变原图内容，做修复 / 取证时用低档；自带 VAE 来自 FLUX.1-schnell（Apache-2.0），商用分发要同时保留两份许可。",
   "alt": ["IceClear/StableSR", "Fanghua-Yu/SUPIR"],
   "scene": "内容创作",
  },
 ],
}

existing_ids, existing_repos = set(), set()
for p in DATA.glob("*.json"):
    if p.name in {"meta.json", "history.json"}:
        continue
    for e in json.loads(p.read_text(encoding="utf-8")):
        existing_ids.add(e.get("id")); existing_repos.add(e.get("repo"))

for fname, rows in NEW.items():
    p = DATA / fname
    data = json.loads(p.read_text(encoding="utf-8"))
    for e in rows:
        assert e["id"] not in existing_ids, e["id"]
        assert e["repo"] not in existing_repos, e["repo"]
        existing_ids.add(e["id"]); existing_repos.add(e["repo"])
        data.append(e)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{fname}: {len(data)}")
print("done")
