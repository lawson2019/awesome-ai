#!/usr/bin/env python3
"""把当天的 star 数追加到 data/history.json，用于计算 1 / 7 / 30 天增量。

每天在 fetch_meta.py 之后跑一次。同一天重复跑会覆盖当天快照。
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
KEEP = 70


def main() -> int:
    meta_path = DATA / "meta.json"
    if not meta_path.exists():
        raise SystemExit("meta.json missing, run fetch_meta.py first")
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    day = meta.get("generated_at")
    stars = {repo: m.get("stars") for repo, m in meta.get("repos", {}).items() if m.get("stars")}
    if not day or not stars:
        raise SystemExit("empty meta")

    path = DATA / "history.json"
    payload = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"snapshots": []}
    snaps = [s for s in payload.get("snapshots", []) if s.get("date") != day]
    snaps.append({"date": day, "count": len(stars), "stars": stars})
    snaps.sort(key=lambda s: s["date"])
    snaps = snaps[-KEEP:]
    path.write_text(json.dumps({"snapshots": snaps}, ensure_ascii=False, separators=(",", ":")),
                    encoding="utf-8")
    print(f"history: {len(snaps)} snapshots, latest {day} with {len(stars)} repos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
