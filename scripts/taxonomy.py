#!/usr/bin/env python3
"""分类体系（v2）：12 个类型，每个类型下 3–5 个二级分类。

类型决定左侧导航，二级分类决定类型内的细筛。
旧数据的 type/scene/tier 会被 migrate_v2.py 迁移到这里定义的体系。
"""
from __future__ import annotations

# 类型顺序 = 侧栏顺序：从「用模型」到「建系统」到「查资料」
TYPES = [
    "模型",
    "Agent 框架",
    "Agent 协议",
    "浏览器与操作",
    "检索增强",
    "推理部署",
    "AI 网关",
    "训练微调",
    "评测观测",
    "生成媒体",
    "开发工具",
    "清单",
]

SUBS: dict[str, list[str]] = {
    "模型": ["LLM", "推理模型", "代码模型", "多模态模型", "语音识别", "嵌入与重排", "端侧小模型"],
    "Agent 框架": ["编排框架", "多智能体", "个人助理", "垂直 Agent"],
    "Agent 协议": ["MCP 服务", "MCP 生态", "Skill", "交互协议"],
    "浏览器与操作": ["浏览器自动化", "电脑操作", "移动端 Agent", "数据采集"],
    "检索增强": ["向量库", "RAG 框架", "文档解析", "GraphRAG", "检索评测"],
    "推理部署": ["推理引擎", "服务化", "端侧推理", "调度与缓存"],
    "AI 网关": ["多模型路由", "密钥与配额", "网关观测"],
    "训练微调": ["微调框架", "分布式训练", "对齐", "数据合成"],
    "评测观测": ["评测基准", "评测框架", "可观测", "安全红队"],
    "生成媒体": ["图像生成", "视频生成", "语音音频", "3D 与数字人"],
    "开发工具": ["AI IDE", "编码 Agent", "ADE", "文档办公"],
    "清单": ["综合清单", "垂直清单", "中文清单", "学习路线"],
}

DEFAULT_SUB = {t: SUBS[t][0] for t in TYPES}

# 状态：替代原来的 tier，同时是「生产可用」筛选的依据
STATUS = ["prod", "beta", "watch", "archive"]
STATUS_LABEL = {"prod": "生产", "beta": "有坑", "watch": "观察", "archive": "归档"}
STATUS_CLASS = {"prod": "s-prod", "beta": "s-beta", "watch": "s-watch", "archive": "s-archive"}
STATUS_COLOR = {"prod": "#ffc857", "beta": "#b8f45f", "watch": "#5ee7ff", "archive": "#6b7089"}
STATUS_ORDER = {"prod": 0, "beta": 1, "watch": 2, "archive": 3}
TIER2STATUS = {"S": "prod", "A": "beta", "watch": "watch", "archive": "archive"}

HOST_LABEL = {"yes": "可自托管", "partial": "部分自托管", "no": "仅云端"}

SUB_ICON = {
    "模型": "model", "Agent 框架": "agent", "Agent 协议": "plug",
    "浏览器与操作": "window", "检索增强": "search", "推理部署": "server",
    "AI 网关": "route", "训练微调": "train", "评测观测": "chart",
    "生成媒体": "image", "开发工具": "code", "清单": "list",
}


# v1 的类目名 → v2 类型（外部投稿 / 旧数据可能还在用）
LEGACY_TYPE = {"Agent": "Agent 框架", "MCP": "Agent 协议", "Skill": "Agent 协议", "多模态": "生成媒体"}


def normalize(item: dict) -> tuple[str, str, str]:
    """返回 (type, sub, status)，兼容旧字段。"""
    t = item.get("type") or "清单"
    t = LEGACY_TYPE.get(t, t)
    if t not in TYPES:
        t = "清单"
    sub = item.get("sub") or DEFAULT_SUB[t]
    if sub not in SUBS[t]:
        sub = DEFAULT_SUB[t]
    status = item.get("status")
    if status not in STATUS:
        status = TIER2STATUS.get(item.get("tier", "A"), "beta")
    return t, sub, status
