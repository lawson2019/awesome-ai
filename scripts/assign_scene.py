#!/usr/bin/env python3
"""为每条项目分配一个主使用场景（v1 的 scene 维度回归，改为按「拿它干什么」切）。

场景 7 个：编程开发 / 工作与生活 / 研究与分析 / 内容创作 / 学习与教学 /
数据与自动化 / 模型与部署。一词条一个主场景；边界项目按关键词与子类先验判定。

用法：python3 scripts/assign_scene.py [--apply]
"""
from __future__ import annotations

import glob
import json
import sys
from collections import Counter, defaultdict

SCENES = ["编程开发", "工作与生活", "研究与分析", "内容创作", "学习与教学", "数据与自动化", "模型与部署"]

# 子类先验：结构清晰的子类权重高，模糊子类权重低，允许关键词改写。
BASE = {
    ("模型", "LLM"): ("研究与分析", 2),
    ("模型", "多模态模型"): ("内容创作", 2),
    ("模型", "语音识别"): ("工作与生活", 2),
    ("模型", "嵌入与重排"): ("研究与分析", 3),
    ("模型", "端侧小模型"): ("模型与部署", 3),
    ("Agent", "编排架构"): ("编程开发", 2),
    ("Agent", "Agent Harness"): ("编程开发", 3),
    ("Agent", "ADE / 工作台"): ("编程开发", 4),
    ("Agent", "多智能体"): ("编程开发", 2),
    ("Agent", "个人助理"): ("工作与生活", 3),
    ("Agent", "编码与开发 Agent"): ("编程开发", 4),
    ("Agent", "移动端 Agent"): ("工作与生活", 3),
    ("Agent", "垂直与办公 Agent"): ("工作与生活", 2),
    ("工具与协议", "MCP 服务"): ("编程开发", 2),
    ("工具与协议", "MCP 开发与生态"): ("编程开发", 3),
    ("工具与协议", "Skill"): ("工作与生活", 2),
    ("工具与协议", "交互协议"): ("编程开发", 3),
    ("工具与协议", "爬虫与采集"): ("数据与自动化", 4),
    ("工具与协议", "浏览器操作"): ("数据与自动化", 3),
    ("工具与协议", "电脑操作"): ("数据与自动化", 3),
    ("检索与知识", "RAG 框架"): ("研究与分析", 4),
    ("检索与知识", "文档解析"): ("研究与分析", 3),
    ("检索与知识", "向量库"): ("研究与分析", 4),
    ("检索与知识", "GraphRAG"): ("研究与分析", 4),
    ("推理与训练", "推理引擎"): ("模型与部署", 4),
    ("推理与训练", "推理服务与部署"): ("模型与部署", 4),
    ("推理与训练", "API 网关与路由"): ("模型与部署", 4),
    ("推理与训练", "端侧推理"): ("模型与部署", 4),
    ("推理与训练", "微调与对齐"): ("研究与分析", 3),
    ("推理与训练", "分布式与数据"): ("研究与分析", 3),
    ("评测与观测", "评测基准"): ("研究与分析", 4),
    ("评测与观测", "评测框架"): ("研究与分析", 3),
    ("评测与观测", "安全与红队"): ("模型与部署", 2),
    ("评测与观测", "可观测与追踪"): ("模型与部署", 2),
    ("生成媒体", "图像生成"): ("内容创作", 4),
    ("生成媒体", "视频生成"): ("内容创作", 4),
    ("生成媒体", "语音音频"): ("内容创作", 3),
    ("生成媒体", "3D 与数字人"): ("内容创作", 4),
    ("清单", "综合清单"): ("学习与教学", 5),
    ("清单", "垂直清单"): ("学习与教学", 5),
    ("清单", "中文与路线"): ("学习与教学", 5),
}

KEYWORDS = {
    "编程开发": ["代码", "编程", "编码", "coder", "coding", "code", "ide", "cli", "开发者", "developer",
              "终端", "git", "调试", "重构", "代码审查", "code review", "sdk", "编译", "测试", "e2e",
              "前端", "后端", "typescript", "python", "rust", "golang", "仓库", "工程", "devops"],
    "工作与生活": ["办公", "文档", "会议", "邮件", "表格", "ppt", "excel", "word", "工作流", "企业",
               "客服", "销售", "crm", "营销", "招聘", "合同", "财务", "协作", "笔记", "日程", "助理",
               "生活", "旅行", "购物", "健康", "社交", "陪伴", "游戏", "食谱", "健身", "穿搭", "家庭", "翻译"],
    "研究与分析": ["研究", "论文", "推理", "评测", "基准", "检索", "rag", "知识库", "数据分析", "科学",
               "学术", "实验", "数据集", "向量", "嵌入", "知识图谱", "检索增强", "思维链", "数学", "复现"],
    "内容创作": ["图像", "视频", "音频", "语音合成", "音乐", "3d", "数字人", "设计", "绘画", "生成",
             "创作", "剪辑", "摄影", "字体", "动画", "配音", "ocr", "文生图", "文生视频", "tts", "虚拟人"],
    "学习与教学": ["学习", "教程", "课程", "清单", "路线", "awesome", "指南", "教学", "tutor", "面试",
               "题库", "科普", "book", "教材", "培训"],
    "数据与自动化": ["爬虫", "采集", "抓取", "浏览器", "电脑操作", "自动化", "rpa", "数据管道", "etl",
                "监控", "运维", "ci/cd", "网页操作", "无头浏览器", "桌面", "流程"],
    "模型与部署": ["推理引擎", "部署", "网关", "服务化", "量化", "端侧", "gpu", "显存", "加速", "托管",
               "模型服务", "可观测", "缓存", "调度", "安全", "红队", "合规", "推理优化"],
}


def assign(e: dict) -> str:
    base, w = BASE.get((e.get("type"), e.get("sub")), ("工作与生活", 2))
    text = " ".join([e.get("name", ""), e.get("zh", "") or "", e.get("summary", "") or "",
                     e.get("notes", "") or "", " ".join(e.get("tags", [])), e.get("sub", "")]).lower()
    scores = defaultdict(int)
    scores[base] += w
    for scene, words in KEYWORDS.items():
        for kw in words:
            if kw in text:
                scores[scene] += 1
    best = max(scores.items(), key=lambda kv: (kv[1], kv[0] == base))
    # 只有明显强于先验才改写，避免「部署引擎因为支持图像」被挪去内容创作
    if best[0] != base and best[1] < scores[base] + 2:
        return base
    return best[0]


def main() -> None:
    apply = "--apply" in sys.argv
    rows = []
    for path in sorted(glob.glob("data/*.json")):
        if path.endswith(("meta.json", "history.json")):
            continue
        items = json.load(open(path, encoding="utf-8"))
        dirty = False
        for e in items:
            s = assign(e)
            if e.get("scene") != s:
                e["scene"] = s
                dirty = True
            rows.append(e)
        if dirty and apply:
            json.dump(items, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    c = Counter(r["scene"] for r in rows)
    print(len(rows), {s: c[s] for s in SCENES})
    if not apply:
        for s in SCENES:
            sample = [r["name"] for r in rows if r["scene"] == s][:8]
            print(s, "→", " / ".join(sample))


if __name__ == "__main__":
    main()
