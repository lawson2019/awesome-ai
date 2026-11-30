#!/usr/bin/env python3
"""分类体系（v3）：12 个类型，每个类型下 3–5 个二级分类。

v3 的改动：拆开原来 63 条的「Agent 协议」——MCP 单独成类、Skill 与交互协议另立
一类；把 7 条的「AI 网关」并入「推理与网关」；删掉 prod/beta/watch 状态标签，
只用可核验的事实（star、最后提交、许可、是否上榜）说话。
"""
from __future__ import annotations

# 类型顺序 = 侧栏顺序：从「用模型」到「建系统」到「查资料」
TYPES = [
    "模型",
    "Agent 框架",
    "MCP",
    "Skill 与协议",
    "浏览器与操作",
    "检索增强",
    "推理与网关",
    "训练微调",
    "评测观测",
    "生成媒体",
    "开发工具",
    "清单",
]

SUBS: dict[str, list[str]] = {
    "模型": ["LLM", "推理模型", "代码模型", "多模态模型", "语音识别", "嵌入与重排", "端侧小模型"],
    "Agent 框架": ["编排框架", "多智能体", "个人助理", "垂直 Agent"],
    "MCP": ["MCP 服务", "MCP 开发", "MCP 生态"],
    "Skill 与协议": ["Skill", "交互协议"],
    "浏览器与操作": ["浏览器自动化", "电脑操作", "移动端 Agent", "数据采集"],
    "检索增强": ["向量库", "RAG 框架", "文档解析", "GraphRAG", "检索评测"],
    "推理与网关": ["推理引擎", "服务化", "端侧推理", "调度与缓存", "AI 网关"],
    "训练微调": ["微调框架", "分布式训练", "对齐", "数据合成"],
    "评测观测": ["评测基准", "评测框架", "可观测", "安全红队"],
    "生成媒体": ["图像生成", "视频生成", "语音音频", "3D 与数字人"],
    "开发工具": ["AI IDE", "编码 Agent", "ADE", "文档办公"],
    "清单": ["综合清单", "垂直清单", "中文清单", "学习路线"],
}

DEFAULT_SUB = {t: SUBS[t][0] for t in TYPES}

HOST_LABEL = {"yes": "可自托管", "partial": "部分自托管", "no": "仅云端"}

SUB_ICON = {
    "模型": "model", "Agent 框架": "agent", "MCP": "plug",
    "Skill 与协议": "skill", "浏览器与操作": "window", "检索增强": "search",
    "推理与网关": "server", "训练微调": "train", "评测观测": "chart",
    "生成媒体": "image", "开发工具": "code", "清单": "list",
}

# 旧类目名 → v3 类型（外部投稿 / 旧数据可能还在用）
LEGACY_TYPE = {
    "Agent": "Agent 框架",
    "多模态": "生成媒体",
    "Agent 协议": "MCP",
    "AI 网关": "推理与网关",
    "推理部署": "推理与网关",
}

LEGACY_SUB = {
    "Agent 协议": {"MCP 服务": "MCP 服务", "MCP 生态": "MCP 生态", "Skill": "Skill", "交互协议": "交互协议"},
    "AI 网关": {"多模型路由": "AI 网关", "网关观测": "AI 网关", "密钥与配额": "AI 网关"},
    "推理部署": {"推理引擎": "推理引擎", "服务化": "服务化", "端侧推理": "端侧推理", "调度与缓存": "调度与缓存"},
}


def normalize(item: dict) -> tuple[str, str]:
    """返回 (type, sub)，兼容旧字段与旧类目。"""
    t = item.get("type") or "清单"
    old_sub = item.get("sub") or ""
    t = LEGACY_TYPE.get(t, t)
    if t not in TYPES:
        t = "清单"
    sub = LEGACY_SUB.get(item.get("type", ""), {}).get(old_sub) or old_sub
    if sub not in SUBS[t]:
        sub = DEFAULT_SUB[t]
    return t, sub
