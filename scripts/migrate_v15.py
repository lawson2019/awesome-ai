#!/usr/bin/env python3
"""v15：在 Agent 下区分「编排架构 / Agent Harness / ADE / 工作台」。

只改 type/sub，不动 id、repo、URL。脚本可重复执行。

判据：
- Agent Harness：包在模型外面的单 Agent 运行外壳，管循环、上下文、工具、权限、沙箱、会话。
- ADE / 工作台：创建、运行、检查 Agent 的开发环境，含 Agentic IDE、桌面工作台、控制台。
- 编排架构：定义多 Agent / 工作流怎么流转，图、角色、handoff、状态机。
- 多智能体保持独立：按角色协作组织，不按运行外壳或开发环境分。
- 编码与开发 Agent 只留具体编码 Agent / IDE 编码插件，不再混入 ADE。
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SKIP = {"meta.json", "history.json"}

# 单 Agent 运行外壳：名字/摘要/仓库明确是 harness 或 Agent 运行时，而不是多 Agent 编排图。
HARNESS = {
    "deepseek-harness",
    "flue",
    "strands-sdk",
    "deer-flow",
    "claude-agent-sdk",
    "smolagents",
    "pydantic-ai",
    "nanocode",
    "antigravity-sdk-python",
    "rocketride",
}

# 开发环境 / 工作台：用来建、跑、看、审 Agent，不是 Agent 本身。
ADE = {
    "stagewise",
    "thinkrail",
    "opensumi",
    "void",
    "nezha",
    "sidex",
    "kilocode",
    "openbitfun",
    "cc-haha",
    "zeron",
    "opcode",
    "aionui",
    "kun",
    "pi-desktop",
    "kandev",
    "theia",
    "t3code",
    "paseo",
    "thclaws",
    "plannotator",
}


def main() -> None:
    seen_harness: set[str] = set()
    seen_ade: set[str] = set()
    changed = 0
    renamed = 0

    for path in sorted(DATA.glob("*.json")):
        if path.name in SKIP:
            continue
        rows = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(rows, list):
            continue
        dirty = False
        for entry in rows:
            if entry.get("type") != "Agent":
                continue
            old_sub = entry.get("sub")
            new_sub = old_sub
            if old_sub == "编排框架":
                new_sub = "编排架构"
                renamed += 1
            if entry.get("id") in HARNESS:
                new_sub = "Agent Harness"
                seen_harness.add(entry["id"])
            elif entry.get("id") in ADE:
                new_sub = "ADE / 工作台"
                seen_ade.add(entry["id"])
            if new_sub != old_sub:
                entry["sub"] = new_sub
                changed += 1
                dirty = True
        if dirty:
            path.write_text(
                json.dumps(rows, ensure_ascii=False, indent=1) + "\n",
                encoding="utf-8",
            )

    missing_harness = sorted(HARNESS - seen_harness)
    missing_ade = sorted(ADE - seen_ade)
    print(f"changed={changed} renamed={renamed}")
    print(f"harness={len(seen_harness)}/{len(HARNESS)} missing={missing_harness}")
    print(f"ade={len(seen_ade)}/{len(ADE)} missing={missing_ade}")


if __name__ == "__main__":
    main()
