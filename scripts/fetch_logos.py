#!/usr/bin/env python3
"""把每个项目所属账号的 GitHub 头像下载到 .cache/logos/，构建时复制进 dist。

抓不到就留空，模板会退回 GitHub 图标。本地/CI 都可跑，已存在的跳过。
"""
from __future__ import annotations

import json
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / ".cache" / "logos"
UA = "Mozilla/5.0 (compatible; awesome-ai-index/1.0)"


def owners() -> list[str]:
    seen: dict[str, None] = {}
    for path in sorted(DATA.glob("*.json")):
        if path.name in {"meta.json", "history.json"}:
            continue
        for e in json.loads(path.read_text(encoding="utf-8")):
            owner = e["repo"].split("/")[0]
            seen[owner.lower()] = owner
    return sorted(seen)


def get(owner: str) -> tuple[str, bool]:
    target = OUT / f"{owner.lower()}.png"
    if target.exists() and target.stat().st_size > 120:
        return owner, True
    urls = [
        f"https://github.com/{owner}.png?size=96",
        f"https://avatars.githubusercontent.com/{owner}?s=96",
        f"https://avatars.githubusercontent.com/{owner.lower()}?s=96",
    ]
    for url in urls:
        for _ in range(2):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=20) as resp:
                    data = resp.read()
                if len(data) > 120:
                    target.write_bytes(data)
                    return owner, True
            except Exception:
                pass
    return owner, False


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    names = owners()
    ok = 0
    with ThreadPoolExecutor(max_workers=8) as pool:
        for i, (owner, good) in enumerate(pool.map(get, names), 1):
            ok += good
            if not good:
                print(f"! logo miss {owner}", file=sys.stderr)
    print(f"logos: {ok}/{len(names)} -> .cache/logos", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
