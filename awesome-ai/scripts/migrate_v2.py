#!/usr/bin/env python3
"""把 v1 数据（type/scene/tier）迁移到 v2（type/sub/status），并补齐模型权重链接。

跑一次即可，重复跑是幂等的。
"""
from __future__ import annotations

import json
from pathlib import Path

from taxonomy import DEFAULT_SUB, SUBS, TYPES, TIER2STATUS

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

MAP: dict[str, tuple[str, str]] = {
    # 模型
    "qwen3": ("模型", "LLM"),
    "deepseek-v3": ("模型", "LLM"),
    "deepseek-r1": ("模型", "推理模型"),
    "llama": ("模型", "LLM"),
    "mistral": ("模型", "LLM"),
    "glm4": ("模型", "LLM"),
    "kimi-k2": ("模型", "LLM"),
    "minimax-01": ("模型", "LLM"),
    "qwen-vl": ("模型", "多模态模型"),
    "internvl": ("模型", "多模态模型"),
    "sam2": ("模型", "多模态模型"),
    "whisper": ("模型", "语音识别"),
    "bge": ("模型", "嵌入与重排"),
    # 生成媒体
    "flux": ("生成媒体", "图像生成"),
    "kokoro": ("生成媒体", "语音音频"),
    "fish-speech": ("生成媒体", "语音音频"),
    "comfyui": ("生成媒体", "图像生成"),
    "diffusers": ("生成媒体", "图像生成"),
    "sd-webui": ("生成媒体", "图像生成"),
    "hunyuanvideo": ("生成媒体", "视频生成"),
    "wan21": ("生成媒体", "视频生成"),
    # Agent 框架 / 开发工具
    "langgraph": ("Agent 框架", "编排框架"),
    "langchain": ("Agent 框架", "编排框架"),
    "crewai": ("Agent 框架", "多智能体"),
    "autogen": ("Agent 框架", "多智能体"),
    "openai-agents": ("Agent 框架", "编排框架"),
    "claude-agent-sdk": ("Agent 框架", "编排框架"),
    "smolagents": ("Agent 框架", "编排框架"),
    "pydantic-ai": ("Agent 框架", "编排框架"),
    "agno": ("Agent 框架", "多智能体"),
    "mastra": ("Agent 框架", "编排框架"),
    "adk-python": ("Agent 框架", "编排框架"),
    "openhands": ("开发工具", "ADE"),
    "aider": ("开发工具", "编码 Agent"),
    "cline": ("开发工具", "编码 Agent"),
    "opencode": ("开发工具", "编码 Agent"),
    "gemini-cli": ("开发工具", "编码 Agent"),
    "codex": ("开发工具", "编码 Agent"),
    "goose": ("开发工具", "编码 Agent"),
    # Agent 协议
    "mcp-servers": ("Agent 协议", "MCP 服务"),
    "mcp-python-sdk": ("Agent 协议", "MCP 服务"),
    "mcp-ts-sdk": ("Agent 协议", "MCP 服务"),
    "fastmcp": ("Agent 协议", "MCP 服务"),
    "mcp-registry": ("Agent 协议", "MCP 服务"),
    "github-mcp-server": ("Agent 协议", "MCP 服务"),
    "mcp-use": ("Agent 协议", "MCP 生态"),
    "context7": ("Agent 协议", "MCP 生态"),
    "serena": ("Agent 协议", "MCP 生态"),
    "anthropic-skills": ("Agent 协议", "Skill"),
    "superpowers": ("Agent 协议", "Skill"),
    "wshobson-agents": ("Agent 协议", "Skill"),
    "agentic-awesome-skills": ("Agent 协议", "Skill"),
    "claude-subagents": ("Agent 协议", "Skill"),
    "claude-cookbooks": ("Agent 协议", "Skill"),
    # 推理部署
    "vllm": ("推理部署", "推理引擎"),
    "sglang": ("推理部署", "推理引擎"),
    "llama-cpp": ("推理部署", "端侧推理"),
    "ollama": ("推理部署", "服务化"),
    "tgi": ("推理部署", "推理引擎"),
    "tensorrt-llm": ("推理部署", "推理引擎"),
    "mlx": ("推理部署", "端侧推理"),
    "exo": ("推理部署", "调度与缓存"),
    "litellm": ("AI 网关", "多模型路由"),
    # 检索增强
    "qdrant": ("检索增强", "向量库"),
    "milvus": ("检索增强", "向量库"),
    "chroma": ("检索增强", "向量库"),
    "weaviate": ("检索增强", "向量库"),
    "pgvector": ("检索增强", "向量库"),
    "faiss": ("检索增强", "向量库"),
    "llama-index": ("检索增强", "RAG 框架"),
    "haystack": ("检索增强", "RAG 框架"),
    "ragflow": ("检索增强", "RAG 框架"),
    "dify": ("检索增强", "RAG 框架"),
    "graphrag": ("检索增强", "GraphRAG"),
    "lightrag": ("检索增强", "GraphRAG"),
    # 训练微调
    "llama-factory": ("训练微调", "微调框架"),
    "unsloth": ("训练微调", "微调框架"),
    "axolotl": ("训练微调", "微调框架"),
    "peft": ("训练微调", "微调框架"),
    "trl": ("训练微调", "对齐"),
    "openrlhf": ("训练微调", "对齐"),
    "verl": ("训练微调", "对齐"),
    "deepspeed": ("训练微调", "分布式训练"),
    "megatron": ("训练微调", "分布式训练"),
    # 评测观测
    "lm-eval": ("评测观测", "评测基准"),
    "promptfoo": ("评测观测", "评测框架"),
    "ragas": ("评测观测", "评测框架"),
    "deepeval": ("评测观测", "评测框架"),
    "langfuse": ("评测观测", "可观测"),
    "phoenix": ("评测观测", "可观测"),
    "opik": ("评测观测", "可观测"),
    # 清单
    "awesome-llm": ("清单", "综合清单"),
    "best-of-ml": ("清单", "综合清单"),
    "genai-guide": ("清单", "学习路线"),
    "awesome-llm-apps": ("清单", "垂直清单"),
    "awesome-ai-agents": ("清单", "垂直清单"),
    "awesome-mcp": ("清单", "垂直清单"),
    "awesome-mcp-zh": ("清单", "中文清单"),
    "awesome-claude-skills": ("清单", "垂直清单"),
    "awesome-claude-code": ("清单", "垂直清单"),
    "llm-course": ("清单", "学习路线"),
    "genai-beginners": ("清单", "学习路线"),
    "ai-agents-beginners": ("清单", "学习路线"),
}

# 开源模型 → 权重下载（HF / ModelScope），只收确认存在的仓库
HUBS: dict[str, list[dict]] = {
    "qwen3": [
        {"k": "hf", "u": "https://huggingface.co/Qwen/Qwen3-8B"},
        {"k": "ms", "u": "https://modelscope.cn/models/Qwen/Qwen3-8B"},
    ],
    "deepseek-v3": [
        {"k": "hf", "u": "https://huggingface.co/deepseek-ai/DeepSeek-V3"},
        {"k": "ms", "u": "https://modelscope.cn/models/deepseek-ai/DeepSeek-V3"},
    ],
    "deepseek-r1": [
        {"k": "hf", "u": "https://huggingface.co/deepseek-ai/DeepSeek-R1"},
        {"k": "ms", "u": "https://modelscope.cn/models/deepseek-ai/DeepSeek-R1"},
    ],
    "llama": [{"k": "hf", "u": "https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct"}],
    "mistral": [{"k": "hf", "u": "https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3"}],
    "glm4": [
        {"k": "hf", "u": "https://huggingface.co/THUDM/glm-4-9b-chat"},
        {"k": "ms", "u": "https://modelscope.cn/models/ZhipuAI/glm-4-9b-chat"},
    ],
    "kimi-k2": [{"k": "hf", "u": "https://huggingface.co/moonshotai/Kimi-K2-Instruct"}],
    "minimax-01": [{"k": "hf", "u": "https://huggingface.co/MiniMaxAI/MiniMax-Text-01"}],
    "qwen-vl": [{"k": "hf", "u": "https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct"}],
    "internvl": [{"k": "hf", "u": "https://huggingface.co/OpenGVLab/InternVL3-8B"}],
    "whisper": [{"k": "hf", "u": "https://huggingface.co/openai/whisper-large-v3"}],
    "bge": [
        {"k": "hf", "u": "https://huggingface.co/BAAI/bge-m3"},
        {"k": "ms", "u": "https://modelscope.cn/models/BAAI/bge-m3"},
    ],
    "kokoro": [{"k": "hf", "u": "https://huggingface.co/hexgrad/Kokoro-82M"}],
    "flux": [{"k": "hf", "u": "https://huggingface.co/black-forest-labs/FLUX.1-dev"}],
    "sam2": [{"k": "hf", "u": "https://huggingface.co/facebook/sam2-hiera-large"}],
    "wan21": [{"k": "hf", "u": "https://huggingface.co/Wan-AI/Wan2.1-T2V-14B"}],
    "hunyuanvideo": [{"k": "hf", "u": "https://huggingface.co/tencent/HunyuanVideo"}],
    "fish-speech": [{"k": "hf", "u": "https://huggingface.co/fishaudio/fish-speech-1.5"}],
}

ORDER = ["id", "name", "zh", "repo", "type", "sub", "status", "summary", "tags",
         "host", "doclang", "notes", "alt", "hubs"]


def dump(path: Path, rows: list[dict]) -> None:
    ordered = []
    for r in rows:
        clean = {k: r[k] for k in ORDER if k in r and r[k] not in (None, "", [])}
        for k, v in r.items():
            if k not in clean and k not in ORDER and k not in {"tier", "scene", "verified"}:
                clean[k] = v
        ordered.append(clean)
    path.write_text(json.dumps(ordered, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    missing, bad_sub, changed = [], [], 0
    for path in sorted(DATA.glob("*.json")):
        if path.name in {"meta.json", "history.json"}:
            continue
        rows = json.loads(path.read_text(encoding="utf-8"))
        out = []
        for r in rows:
            t, sub = MAP.get(r["id"], (r.get("type", "清单"), DEFAULT_SUB.get(r.get("type", "清单"), "综合清单")))
            if r["id"] not in MAP:
                missing.append(r["id"])
                # 新条目若已写好 type/sub 就沿用
                t = r.get("type", t)
                sub = r.get("sub", sub)
            if t not in TYPES:
                t = "清单"
            if sub not in SUBS[t]:
                bad_sub.append((r["id"], t, sub))
                sub = DEFAULT_SUB[t]
            status = r.get("status") or TIER2STATUS.get(r.get("tier", "A"), "beta")
            r["type"], r["sub"], r["status"] = t, sub, status
            if r["id"] in HUBS and not r.get("hubs"):
                r["hubs"] = HUBS[r["id"]]
            r.pop("tier", None)
            r.pop("scene", None)
            changed += 1
            out.append(r)
        dump(path, out)

    print(f"migrated {changed} entries")
    if missing:
        print("无显式映射（沿用原 type/sub）:", ", ".join(missing))
    if bad_sub:
        print("非法 sub 已回落:", bad_sub)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
