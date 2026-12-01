#!/usr/bin/env python3
"""增量抓取：只补 data/meta.json 里缺失的仓库，复用 fetch_meta.fetch_one。"""
from __future__ import annotations

import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_meta import DATA, fetch_one  # noqa: E402


def main() -> int:
    entries = []
    for path in sorted(DATA.glob("*.json")):
        if path.name in {"meta.json", "history.json"}:
            continue
        rows = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(rows, list):
            entries.extend(r for r in rows if isinstance(r, dict) and r.get("repo") and r.get("source") != "hf")
    repos = sorted({e["repo"] for e in entries})

    meta_path = DATA / "meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    have = meta.get("repos", {})
    missing = [r for r in repos if r not in have or have[r].get("error")]
    print(f"repos={len(repos)} have={len(have)} missing={len(missing)}", file=sys.stderr)
    if not missing:
        return 0

    failed = []
    with ThreadPoolExecutor(max_workers=10) as pool:
        for i, row in enumerate(pool.map(fetch_one, missing), 1):
            have[row["repo"]] = row
            if row.get("error"):
                failed.append(row["repo"])
            if i % 25 == 0 or i == len(missing):
                print(f"[{i}/{len(missing)}] {row['repo']} {row.get('stars')} {row.get('error','')}",
                      file=sys.stderr)

    # 失败的重试一轮
    if failed:
        print(f"retry {len(failed)}", file=sys.stderr)
        with ThreadPoolExecutor(max_workers=5) as pool:
            for row in pool.map(fetch_one, failed):
                if not row.get("error"):
                    have[row["repo"]] = row

    still = [r for r in missing if have.get(r, {}).get("error")]
    meta["repos"] = have
    meta["count"] = len(have)
    meta["generated_at"] = time.strftime("%Y-%m-%d")
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"done count={len(have)} failed={len(still)}", file=sys.stderr)
    if still:
        print("\n".join(still), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
