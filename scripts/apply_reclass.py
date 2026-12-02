#!/usr/bin/env python3
"""把分类复核补丁（.cache/reclass/*.json）合并回 data/*.json。

补丁格式：
    {"patches": [
      {"file": "agents.json", "id": "langgraph",
       "also": {"types": [], "subs": [["Agent", "多智能体"]], "scenes": []},
       "reclass": null, "why": "..."}
    ]}

- `also` 只写次归属，主分类不重复写；空数组会被丢掉。
- `reclass` 写 {type, sub, scene} 时改主分类，三项必须齐全。
- 幂等：重复执行结果一致；找不到的 id 会列出来但不写。

用法：python3 scripts/apply_reclass.py [补丁文件 ...]
      不带参数时读取 .cache/reclass/*.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CACHE = ROOT / ".cache" / "reclass"


def clean_also(also: dict | None) -> dict | None:
    if not also:
        return None
    out = {k: v for k, v in also.items() if v}
    return out or None


def main() -> int:
    files = [Path(p) for p in sys.argv[1:]] or sorted(CACHE.glob("*.json"))
    if not files:
        raise SystemExit("no patch files")

    payloads: dict[str, list[dict]] = {}
    for path in files:
        blob = json.loads(path.read_text(encoding="utf-8"))
        for patch in blob.get("patches", []):
            name = patch.get("file") or blob.get("file")
            if not name:
                raise SystemExit(f"{path.name}: patch without `file`: {patch.get('id')}")
            patch["file"] = name
            payloads.setdefault(name, []).append(patch)

    stats = {"also": 0, "reclass": 0, "missing": [], "skipped": 0}
    for name, patches in payloads.items():
        path = DATA / name
        if not path.exists():
            raise SystemExit(f"data file not found: {name}")
        entries = json.loads(path.read_text(encoding="utf-8"))
        by_id = {e["id"]: e for e in entries}
        touched = 0
        for patch in patches:
            eid = patch["id"]
            entry = by_id.get(eid)
            if entry is None:
                stats["missing"].append(f"{name}:{eid}")
                continue
            changed = False
            also = clean_also(patch.get("also"))
            if also:
                if entry.get("also") != also:
                    entry["also"] = also
                    stats["also"] += 1
                    changed = True
            else:
                stats["skipped"] += 1
            rec = patch.get("reclass")
            if rec:
                for key in ("type", "sub", "scene"):
                    if not rec.get(key):
                        raise SystemExit(f"{name}:{eid}: reclass missing `{key}`")
                if any(entry.get(k) != rec[k] for k in ("type", "sub", "scene")):
                    entry["type"], entry["sub"], entry["scene"] = rec["type"], rec["sub"], rec["scene"]
                    stats["reclass"] += 1
                    changed = True
            if changed:
                touched += 1
        if touched:
            path.write_text(json.dumps(entries, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{name}: {touched} entries updated / {len(patches)} patches")

    print(f"also={stats['also']} reclass={stats['reclass']} skipped={stats['skipped']}")
    if stats["missing"]:
        print("missing ids:", ", ".join(stats["missing"][:10]))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
