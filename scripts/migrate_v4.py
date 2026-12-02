#!/usr/bin/env python3
"""把 data/*.json 迁移到 v4 分类（8 类 / 36 二级）。

用法：python3 scripts/migrate_v4.py [--apply]
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from taxonomy import SUBS, TYPES, normalize  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def main() -> int:
    apply = "--apply" in sys.argv
    move: Counter = Counter()
    bad = 0
    payload: dict[Path, list[dict]] = {}
    for path in sorted(DATA.glob("*.json")):
        if path.name in {"meta.json", "history.json"}:
            continue
        rows = json.loads(path.read_text(encoding="utf-8"))
        for e in rows:
            old = (e.get("type", ""), e.get("sub", ""))
            t, s = normalize(e)
            if old != (t, s):
                move[(old, (t, s))] += 1
            e["type"], e["sub"] = t, s
            if t not in TYPES or s not in SUBS[t]:
                bad += 1
        payload[path] = rows

    for (old, new), n in sorted(move.items(), key=lambda kv: -kv[1]):
        print(f"{n:5d}  {old[0]} / {old[1]}  ->  {new[0]} / {new[1]}")

    counter = Counter()
    for rows in payload.values():
        for e in rows:
            counter[(e["type"], e["sub"])] += 1
    print("\n迁移后分布：")
    for t in TYPES:
        total = sum(v for (tt, _), v in counter.items() if tt == t)
        subs = "、".join(f"{s} {counter[(t, s)]}" for s in SUBS[t] if counter[(t, s)])
        print(f"  {t:6s} {total:4d} | {subs}")
    print(f"\ntotal={sum(counter.values())} bad={bad} changes={sum(move.values())}")
    if apply:
        for path, rows in payload.items():
            path.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("written")
    else:
        print("dry-run（加 --apply 写入）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
