#!/usr/bin/env python3
"""逐条核验候选：HTTP 200 / star / 是否归档。输出 JSON。"""
from __future__ import annotations

import json
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

UA = "Mozilla/5.0 (compatible; awesome-ai-index/1.0)"
RE_STARS = re.compile(r'"stargazerCount":(\d+)')
ARCHIVED = "This repository has been archived"


def check(repo: str) -> dict:
    for attempt in range(3):
        try:
            req = urllib.request.Request(f"https://github.com/{repo}", headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=25) as r:
                html = r.read().decode("utf-8", "ignore")
            m = RE_STARS.search(html)
            return {"repo": repo, "http": 200, "stars": int(m.group(1)) if m else None,
                    "archived": ARCHIVED in html, "ok": True}
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return {"repo": repo, "http": 404, "stars": None, "archived": False, "ok": False}
            time.sleep(1.5 * (attempt + 1))
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    return {"repo": repo, "http": 0, "stars": None, "archived": False, "ok": False}


def main() -> int:
    src = Path(sys.argv[1])
    rows = json.loads(src.read_text(encoding="utf-8"))
    repos = [r["repo"] for r in rows]
    out = []
    with ThreadPoolExecutor(max_workers=10) as pool:
        for i, row in enumerate(pool.map(check, repos), 1):
            out.append(row)
            if i % 25 == 0:
                print(f"{i}/{len(repos)}", file=sys.stderr)
    Path(sys.argv[2]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    bad = [r for r in out if not r["ok"] or (r["stars"] or 0) < 1000 or r["archived"]]
    print(f"checked={len(out)} bad={len(bad)}", file=sys.stderr)
    for r in bad:
        print(r, file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
