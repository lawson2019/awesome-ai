#!/usr/bin/env python3
"""v5 迁移：把「浏览器与电脑操作」拆成「浏览器操作 / 电脑操作」，并移入「工具与协议」。

用法：python3 scripts/migrate_v5.py [--apply]
不带 --apply 只打印统计。
"""
from __future__ import annotations

import glob
import json
import sys

from taxonomy import normalize

BROWSER = {
    "agent-browser", "browser-use", "browserless", "browser-skill", "ego-lite", "lavague",
    "lightpanda", "magnitude-browser-agent", "moli", "nanobrowser", "obscura", "openbrowser",
    "opencli", "page-agent", "pinchtab", "playwright", "playwriter", "shortest", "stagehand",
    "stealth-browser-mcp", "steel-browser", "webcmd", "skyvern", "e2e-test",
}

COMPUTER = {
    "agent-desktop", "agent-s", "atomic-agent", "autocua", "cogagent", "computer-use-ootb",
    "cua", "dsh-windows-mcp", "e2b-desktop", "fara", "gemini-computer-use", "ghost-os", "lcu",
    "longhorizon-harness", "mai-ui", "omniparser", "open-computer-use", "open-interpreter",
    "openadapt", "robotgo", "showui", "terminator-cua", "turix-cua", "typesafe-cua",
    "ui-tars-desktop", "ui-venus", "windows-mcp", "desktop-companion-b", "everywhere-assistant",
    "screenpipe", "skill-recorder", "clawgui", "local-file-organizer",
}

SPECIAL = {
    "cc-haha": ("Agent", "编码与开发 Agent"),
    "agent-zero": ("Agent", "编排框架"),
    "memoh-agents": ("Agent", "多智能体"),
    "openagent": ("Agent", "个人助理"),
    "automate-assistant": ("工具与协议", "MCP 服务"),
    "ai-goofish-monitor": ("工具与协议", "爬虫与采集"),
    "crawlee": ("工具与协议", "爬虫与采集"),
}


def target(item: dict) -> tuple[str, str]:
    if item.get("sub") == "浏览器与电脑操作":
        i = item["id"]
        if i in BROWSER:
            return "工具与协议", "浏览器操作"
        if i in COMPUTER:
            return "工具与协议", "电脑操作"
        if i in SPECIAL:
            return SPECIAL[i]
        raise SystemExit(f"未分类: {i}")
    return normalize(item)


def main() -> None:
    apply = "--apply" in sys.argv
    changed = 0
    total = 0
    seen = set()
    for f in sorted(glob.glob("data/*.json")):
        if f.endswith(("meta.json", "history.json")):
            continue
        rows = json.load(open(f, encoding="utf-8"))
        dirty = False
        for e in rows:
            total += 1
            t, s = target(e)
            if t != e["type"] or s != e["sub"]:
                changed += 1
                e["type"], e["sub"] = t, s
                dirty = True
            if e["sub"] in ("浏览器与电脑操作",):
                raise SystemExit("归一失败: " + e["id"])
        if dirty and apply:
            json.dump(rows, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"total={total} changes={changed} apply={apply}")


if __name__ == "__main__":
    main()
