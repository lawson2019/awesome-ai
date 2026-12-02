#!/usr/bin/env python3
"""v2 → v3 数据迁移。

1) 拆「Agent 协议」：MCP 独立成类，Skill / 交互协议 另成一类
2) 「AI 网关」并入「推理与网关」
3) 删除 status 字段（prod / beta / watch / archive）

幂等，可重复执行。
"""
from __future__ import annotations

import json
from pathlib import Path

import sys

sys.path.insert(0, str(Path(__file__).parent))
from taxonomy import SUBS, TYPES  # noqa: E402

DATA = Path(__file__).resolve().parent.parent / "data"

# 这些是 SDK / 协议实现，不是可直接接入的 MCP Server
MCP_DEV = {
    "mcp-python-sdk", "mcp-ts-sdk", "mcp-go-sdk", "mcp-csharp-sdk", "mcp-rust-sdk",
    "fastmcp", "mcp-registry", "mcp-inspector",
}


def convert(item: dict) -> dict:
    item.pop("status", None)
    t, sub = item.get("type", ""), item.get("sub", "")
    if t == "Agent 协议":
        if sub in {"Skill", "交互协议"}:
            item["type"] = "Skill 与协议"
        else:
            item["type"] = "MCP"
            if item.get("id") in MCP_DEV:
                sub = "MCP 开发"
            elif sub == "MCP 生态":
                sub = "MCP 生态"
            else:
                sub = "MCP 服务"
    elif t == "AI 网关":
        item["type"] = "推理与网关"
        sub = "AI 网关"
    elif t == "推理部署":
        item["type"] = "推理与网关"
    item["sub"] = sub
    # 兜底：类型/二级不合法就落到该类型第一个二级
    if item["type"] not in TYPES:
        item["type"] = "清单"
    if item["sub"] not in SUBS[item["type"]]:
        item["sub"] = SUBS[item["type"]][0]
    return item


def main() -> None:
    changed = 0
    for path in sorted(DATA.glob("*.json")):
        if path.name in {"meta.json", "history.json"}:
            continue
        rows = json.loads(path.read_text(encoding="utf-8"))
        for item in rows:
            before = dict(item)
            convert(item)
            if item != before:
                changed += 1
        path.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"migrated {changed} entries")


if __name__ == "__main__":
    main()
