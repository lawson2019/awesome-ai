#!/usr/bin/env python3
"""分类体系（v5）：8 个类型，按「你要做什么决定」切分。

v5 的改动：
- 把散在「Agent 框架 / 浏览器与操作 / 开发工具」里的 Agent 类项目合并成 **Agent**：
  编排、多智能体、个人助理、编码与开发（编码 Agent + AI IDE + ADE）、移动端、垂直与办公。
- **浏览器操作 / 电脑操作**从 Agent 拆出来，落到「工具与协议」下，各成一个二级。
- 「MCP」与「Skill 与协议」合成 **工具与协议**；爬虫/数据采集也归到这里。
- 「推理与网关」与「训练微调」合成 **推理与训练**。
- 类型 12 → 8，二级 50 → 37。
- v13：拆「安全与可观测」为「安全与红队 / 可观测与追踪」，拆「服务化与网关」为「推理服务与部署 / API 网关与路由」，二级 37 → 39。
- v15：Agent 下把三个容易混的概念拆开——「编排架构」（多 Agent / 工作流怎么流转）、
  「Agent Harness」（单 Agent 的运行外壳：循环、上下文、工具、权限、沙箱）、
  「ADE / 工作台」（创建、运行、检查 Agent 的开发环境）。二级 39 → 41。
"""
from __future__ import annotations

TYPES = [
    "模型",
    "Agent",
    "工具与协议",
    "检索与知识",
    "推理与训练",
    "评测与观测",
    "生成媒体",
    "清单",
]

SUBS: dict[str, list[str]] = {
    "模型": ["LLM", "多模态模型", "语音识别", "嵌入与重排", "端侧小模型"],
    "Agent": ["编排架构", "Agent Harness", "ADE / 工作台", "多智能体",
              "个人助理", "编码与开发 Agent", "移动端 Agent", "垂直与办公 Agent"],
    "工具与协议": ["MCP 服务", "MCP 开发与生态", "Skill", "交互协议", "爬虫与采集",
              "浏览器操作", "电脑操作"],
    "检索与知识": ["RAG 框架", "文档解析", "向量库", "GraphRAG"],
    "推理与训练": ["推理引擎", "推理服务与部署", "API 网关与路由", "端侧推理", "微调与对齐", "分布式与数据"],
    "评测与观测": ["评测基准", "评测框架", "安全与红队", "可观测与追踪"],
    "生成媒体": ["图像生成", "视频生成", "代码生成视频", "语音音频", "3D 与数字人"],
    "清单": ["综合清单", "垂直清单", "中文与路线"],
}

# 使用场景（v1 的 scene 维度回归）：一个项目一个主场景，回答「拿它干什么」。
SCENES = ["编程开发", "工作与生活", "研究与分析", "内容创作", "学习与教学", "数据与自动化", "模型与部署"]

SCENE_DESC = {
    "编程开发": "写代码、代码审查、IDE 与编码 Agent、开发者工具",
    "工作与生活": "办公文档、会议、助理、客服销售、个人生活",
    "研究与分析": "论文、推理、RAG、知识库、评测与数据分析",
    "内容创作": "图像、视频、音频、3D、设计与写作",
    "学习与教学": "教程、课程、清单、路线与面试",
    "数据与自动化": "爬虫、浏览器与电脑操作、RPA、数据管道",
    "模型与部署": "推理引擎、网关、量化、端侧、训练与运维",
}

SCENE_ICON = {
    "编程开发": "code",
    "工作与生活": "work",
    "研究与分析": "search",
    "内容创作": "image",
    "学习与教学": "list",
    "数据与自动化": "plug",
    "模型与部署": "server",
}

DEFAULT_SUB = {t: SUBS[t][0] for t in TYPES}

HOST_LABEL = {"yes": "可自托管", "partial": "部分自托管", "no": "仅云端"}

SUB_ICON = {
    "模型": "model", "Agent": "agent", "工具与协议": "plug", "检索与知识": "search",
    "推理与训练": "server", "评测与观测": "chart", "生成媒体": "image", "清单": "list",
}

# 旧类目名 → v4 类型（外部投稿 / 旧数据可能还在用）
LEGACY_TYPE = {
    "Agent 框架": "Agent",
    "浏览器与操作": "Agent",
    "开发工具": "Agent",
    "MCP": "工具与协议",
    "Skill 与协议": "工具与协议",
    "检索增强": "检索与知识",
    "推理与网关": "推理与训练",
    "训练微调": "推理与训练",
    "评测观测": "评测与观测",
    # v3 之前
    "Agent": "Agent",
    "Agent 协议": "工具与协议",
    "AI 网关": "推理与训练",
    "推理部署": "推理与训练",
    "多模态": "生成媒体",
}

LEGACY_SUB = {
    "模型": {"推理模型": "LLM", "代码模型": "LLM"},
    "Agent": {"编排框架": "编排架构", "ADE": "ADE / 工作台", "AI IDE": "ADE / 工作台"},
    "Agent 框架": {"垂直 Agent": "垂直与办公 Agent"},
    "浏览器与操作": {
        "浏览器自动化": "浏览器操作",
        "电脑操作": "电脑操作",
        "移动端 Agent": "移动端 Agent",
        "数据采集": "爬虫与采集",
    },
    "开发工具": {
        "编码 Agent": "编码与开发 Agent",
        "AI IDE": "ADE / 工作台",
        "ADE": "ADE / 工作台",
        "文档办公": "垂直与办公 Agent",
    },
    "MCP": {"MCP 开发": "MCP 开发与生态", "MCP 生态": "MCP 开发与生态"},
    "检索增强": {"检索评测": "RAG 框架"},
    "推理与网关": {"服务化": "推理服务与部署", "调度与缓存": "推理服务与部署",
              "AI 网关": "API 网关与路由", "多模型路由": "API 网关与路由",
              "网关观测": "API 网关与路由", "密钥与配额": "API 网关与路由"},
    "训练微调": {"微调框架": "微调与对齐", "对齐": "微调与对齐",
              "分布式训练": "分布式与数据", "数据合成": "分布式与数据"},
    "评测观测": {"可观测": "可观测与追踪", "安全红队": "安全与红队"},
    "推理与训练": {"服务化与网关": "推理服务与部署"},
    "评测与观测": {"安全与可观测": "安全与红队"},
    "清单": {"中文清单": "中文与路线", "学习路线": "中文与路线"},
    # v3 之前
    "Agent 协议": {"MCP 服务": "MCP 服务", "MCP 生态": "MCP 开发与生态", "Skill": "Skill", "交互协议": "交互协议"},
}


def normalize(item: dict) -> tuple[str, str]:
    """返回 (type, sub)，兼容旧字段与旧类目。"""
    old_type = item.get("type") or "清单"
    old_sub = item.get("sub") or ""
    # 爬虫/数据采集从「浏览器与操作」挪到「工具与协议」
    if old_type == "浏览器与操作" and old_sub == "数据采集":
        return "工具与协议", "爬虫与采集"
    if old_type == "浏览器与操作" and old_sub == "浏览器自动化":
        return "工具与协议", "浏览器操作"
    if old_type == "浏览器与操作" and old_sub == "电脑操作":
        return "工具与协议", "电脑操作"
    # v4 的合并二级拆开：浏览器操作 / 电脑操作都归「工具与协议」
    if old_sub == "浏览器与电脑操作":
        return "工具与协议", "电脑操作"
    t = LEGACY_TYPE.get(old_type, old_type)
    if t not in TYPES:
        t = "清单"
    old_sub = item.get("sub") or ""
    sub = LEGACY_SUB.get(old_type, {}).get(old_sub) or old_sub
    if sub not in SUBS[t]:
        sub = DEFAULT_SUB[t]
    return t, sub


# ---------------------------------------------------------------------------
# 英文显示名（只用于界面语言切换，不改数据、不改 URL、不影响 SEO 的中文正文）
# 原则：短、可放进像素风按钮；不做机器翻译，摘要/坑仍保留中文。
# ---------------------------------------------------------------------------
EN_TYPE = {
    "模型": "Models",
    "Agent": "Agents",
    "工具与协议": "Tools & Protocols",
    "检索与知识": "RAG & Knowledge",
    "推理与训练": "Inference & Training",
    "评测与观测": "Eval & Observability",
    "生成媒体": "Generative Media",
    "清单": "Lists",
}

EN_SUB = {
    "模型": {
        "LLM": "LLM", "多模态模型": "Multimodal", "语音识别": "Speech Recognition",
        "嵌入与重排": "Embedding & Rerank", "端侧小模型": "On-device Models",
    },
    "Agent": {
        "编排架构": "Orchestration", "Agent Harness": "Agent Harness",
        "ADE / 工作台": "ADE / Workbench", "多智能体": "Multi-agent",
        "个人助理": "Personal Assistant", "编码与开发 Agent": "Coding Agent",
        "移动端 Agent": "Mobile Agent", "垂直与办公 Agent": "Vertical & Office",
    },
    "工具与协议": {
        "MCP 服务": "MCP Servers", "MCP 开发与生态": "MCP Dev & Ecosystem",
        "Skill": "Skills", "交互协议": "Interaction Protocols",
        "爬虫与采集": "Crawling", "浏览器操作": "Browser Automation",
        "电脑操作": "Computer Use",
    },
    "检索与知识": {
        "RAG 框架": "RAG Frameworks", "文档解析": "Doc Parsing",
        "向量库": "Vector DBs", "GraphRAG": "GraphRAG",
    },
    "推理与训练": {
        "推理引擎": "Inference Engines", "推理服务与部署": "Serving & Deploy",
        "API 网关与路由": "API Gateway", "端侧推理": "On-device Inference",
        "微调与对齐": "Fine-tuning", "分布式与数据": "Distributed & Data",
    },
    "评测与观测": {
        "评测基准": "Benchmarks", "评测框架": "Eval Frameworks",
        "安全与红队": "Security & Red Team", "可观测与追踪": "Observability",
    },
    "生成媒体": {
        "图像生成": "Image", "视频生成": "Video", "代码生成视频": "Code-to-Video",
        "语音音频": "Speech & Audio", "3D 与数字人": "3D & Avatars",
    },
    "清单": {
        "综合清单": "General Lists", "垂直清单": "Niche Lists",
        "中文与路线": "Chinese & Roadmaps",
    },
}

EN_SCENE = {
    "编程开发": "Coding",
    "工作与生活": "Work & Life",
    "研究与分析": "Research",
    "内容创作": "Content",
    "学习与教学": "Learning",
    "数据与自动化": "Data & Automation",
    "模型与部署": "Model & Deploy",
}

EN_HOST = {"yes": "Self-host", "partial": "Partial self-host", "no": "Cloud only"}
EN_DOCLANG = {"英文": "English", "中文": "Chinese", "双语": "Bilingual"}
