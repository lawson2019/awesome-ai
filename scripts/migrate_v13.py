#!/usr/bin/env python3
"""v13：按评估报告拆两个混装二级，并统一 ASR / 聊天前端 / 检索基准判据。

只改 type/sub，不动 id、repo、URL。脚本可重复执行。
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SKIP = {"meta.json", "history.json"}

# 安全与可观测：按「主用途」拆成安全红队 / 可观测追踪
OBS = {
    "langfuse", "phoenix", "opik", "openllmetry", "langwatch", "wandb", "mlflow",
    "openlit", "pandaprobe", "latitude", "openinference", "logfire", "laminar",
    "coze-loop", "agentops", "pezzo",
    # 从服务化与网关迁入
    "helicone", "orcareplay",
    # 从微调与对齐迁入
    "lit-interpretability",
}

# 服务化与网关：推理服务 / API 网关 / 杂项
SERVING = {
    "ollama", "exo", "triton-server", "kserve", "dynamo", "llm-d", "openllm",
    "gpustack", "sie", "lemonade", "lorax", "ramalama", "mlc-llm", "rapid-mlx",
    "litserve", "mlx-serve", "bentoml", "seldon-core", "kvcached", "infinity-emb",
    "gradio", "gptcache",
}
GATEWAY = {
    "one-api", "new-api", "portkey-gateway", "higress", "agent-router", "litellm",
    "omniroute", "cliproxyapi", "bricksllm", "manifest-llm-gateway", "kong",
    "gpt-load", "respan-gateway", "bifrost", "apipark", "apisix", "gomodel",
    "tensorzero", "vllm-semantic-router", "orcarouter-lite", "opencodex", "coai",
    "rtk", "deepreasoning", "clawrouter", "weave-router", "octopus-llm",
    "semantic-router-lib", "tokenhub", "cascadeflow", "llmgateway", "casdoor",
}
MISC = {
    "rocketride": ("Agent", "编排框架"),
    "memori": ("Agent", "编排框架"),
    "memvid": ("Agent", "编排框架"),
    "metaflow": ("推理与训练", "分布式与数据"),
    "librechat": ("Agent", "个人助理"),
    "helicone": ("评测与观测", "可观测与追踪"),
    "orcareplay": ("评测与观测", "可观测与追踪"),
    "private-gpt": ("检索与知识", "RAG 框架"),
}

# 判据修正：明确错位与统一口径
SCENE = {
    "librechat": "工作与生活",
    "rocketride": "编程开发",
    "memori": "编程开发",
    "memvid": "编程开发",
    "private-gpt": "研究与分析",
}

DIRECT = {
    "mteb": ("评测与观测", "评测基准"),
    "beir": ("评测与观测", "评测基准"),
    "vectordbbench": ("评测与观测", "评测基准"),
    "lit-interpretability": ("评测与观测", "可观测与追踪"),
    # ASR 模型 / 专用工具链统一归模型侧；TTS / 克隆 / 音乐留在语音音频
    "whisper-cpp": ("模型", "语音识别"),
    "faster-whisper": ("模型", "语音识别"),
    "funasr": ("模型", "语音识别"),
    "sensevoice": ("模型", "语音识别"),
    "sherpa-onnx": ("模型", "语音识别"),
    "espnet": ("模型", "语音识别"),
    "gpa-speech": ("模型", "语音识别"),
    "librechat": ("Agent", "个人助理"),
    "private-gpt": ("检索与知识", "RAG 框架"),
    "metaflow": ("推理与训练", "分布式与数据"),
    "rocketride": ("Agent", "编排框架"),
    "memori": ("Agent", "编排框架"),
    "memvid": ("Agent", "编排框架"),
    "helicone": ("评测与观测", "可观测与追踪"),
    "orcareplay": ("评测与观测", "可观测与追踪"),
}


def main() -> int:
    rows = []
    files = {}
    for path in sorted(DATA.glob("*.json")):
        if path.name in SKIP:
            continue
        items = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(items, list):
            continue
        files[path] = items
        rows.extend(items)

    by_id = {r["id"]: r for r in rows}
    old_service = {r["id"] for r in rows if r.get("sub") == "服务化与网关"}
    old_safety = {r["id"] for r in rows if r.get("sub") == "安全与可观测"}

    if old_service:
        assert SERVING | GATEWAY | set(MISC) == old_service, (
            "服务化与网关拆分不完整: " + str(sorted((SERVING | GATEWAY | set(MISC)) ^ old_service))
        )
        assert not (SERVING & GATEWAY or SERVING & set(MISC) or GATEWAY & set(MISC))
        for rid in SERVING:
            by_id[rid]["type"], by_id[rid]["sub"] = "推理与训练", "推理服务与部署"
        for rid in GATEWAY:
            by_id[rid]["type"], by_id[rid]["sub"] = "推理与训练", "API 网关与路由"
        for rid, target in MISC.items():
            by_id[rid]["type"], by_id[rid]["sub"] = target

    if old_safety:
        security = old_safety - OBS
        assert security | (old_safety & OBS) == old_safety
        for rid in security:
            by_id[rid]["type"], by_id[rid]["sub"] = "评测与观测", "安全与红队"
        for rid in OBS:
            by_id[rid]["type"], by_id[rid]["sub"] = "评测与观测", "可观测与追踪"

    for rid, target in DIRECT.items():
        if rid in by_id:
            by_id[rid]["type"], by_id[rid]["sub"] = target

    for rid, scene in SCENE.items():
        if rid in by_id:
            by_id[rid]["scene"] = scene

    for path, items in files.items():
        path.write_text(json.dumps(items, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    valid = {r["repo"] for r in rows}
    meta_path = DATA / "meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    meta["repos"] = {k: v for k, v in meta.get("repos", {}).items() if k in valid}
    meta["count"] = len(meta["repos"])
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print(f"v13 migrated {len(rows)} entries; meta {meta['count']}")
    print(f"service {len(old_service)} -> serving {len(SERVING)}, gateway {len(GATEWAY)}, misc {len(MISC)}")
    print(f"safety {len(old_safety)} -> security {len(old_safety - OBS)}, observability {len(old_safety & OBS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
