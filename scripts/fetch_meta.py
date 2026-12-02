#!/usr/bin/env python3
"""抓取 GitHub 元数据（star / 最后提交 / 许可），写入 data/meta.json。

只用标准库，方便在 GitHub Actions 里直接跑。
数据源是仓库公开页面与 commits atom feed，不消耗 API 配额。
"""
from __future__ import annotations

import json
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
UA = "Mozilla/5.0 (compatible; awesome-ai-index/1.0)"

RE_STARS = re.compile(r'"stargazerCount":(\d+)')
RE_UPDATED = re.compile(r"<updated>([^<]+)</updated>")


def get(url: str, timeout: int = 25) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", "ignore")


def fetch_one(repo: str) -> dict:
    for attempt in range(3):
        try:
            html = get(f"https://github.com/{repo}")
            stars = RE_STARS.search(html)
            feed = get(f"https://github.com/{repo}/commits.atom")
            updated = RE_UPDATED.search(feed)
            lic = ""
            try:
                badge = json.loads(get(f"https://img.shields.io/github/license/{repo}.json"))
                lic = badge.get("message", "")
                if lic.lower() in {"unknown", "not found", "invalid"}:
                    lic = "NOASSERTION"
            except Exception:
                lic = ""
            return {
                "repo": repo,
                "stars": int(stars.group(1)) if stars else None,
                "updated": (updated.group(1)[:10] if updated else None),
                "license": lic or "NOASSERTION",
            }
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return {"repo": repo, "stars": None, "updated": None, "license": "", "error": "404"}
            time.sleep(1.5 * (attempt + 1))
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    return {"repo": repo, "stars": None, "updated": None, "license": "", "error": "failed"}


def main() -> int:
    entries = []
    all_repos: set[str] = set()
    for path in sorted(DATA.glob("*.json")):
        if path.name in {"meta.json", "history.json"}:
            continue
        rows = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(rows, list):
            continue
        all_repos.update(r["repo"] for r in rows if isinstance(r, dict) and r.get("repo"))
        entries.extend(r for r in rows if isinstance(r, dict) and r.get("repo") and r.get("source") != "hf")

    repos = sorted({e["repo"] for e in entries})
    print(f"repos: {len(repos)}", file=sys.stderr)

    meta = {}
    # 保留 HF 条目的元数据（由 fetch_hf.py 维护）
    if (DATA / "meta.json").exists():
        try:
            old = json.loads((DATA / "meta.json").read_text(encoding="utf-8")).get("repos", {})
            meta = {k: v for k, v in old.items() if v.get("source") == "hf"}
        except Exception:
            meta = {}
    with ThreadPoolExecutor(max_workers=4) as pool:
        for i, row in enumerate(pool.map(fetch_one, repos), 1):
            meta[row["repo"]] = row
            flag = "!" if row.get("error") else " "
            print(f"{flag} [{i}/{len(repos)}] {row['repo']} {row.get('stars')} {row.get('updated')} {row.get('license')}",
                  file=sys.stderr)

    # 清掉已删除条目遗留的幽灵记录，保证 meta 与 data 一一对应
    valid = all_repos
    meta = {k: v for k, v in meta.items() if k in valid}
    out = {
        "generated_at": time.strftime("%Y-%m-%d"),
        "count": len(meta),
        "repos": meta,
    }
    (DATA / "meta.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    bad = [r for r, m in meta.items() if m.get("error")]
    print(f"done. failed={len(bad)}", file=sys.stderr)
    if bad:
        print("\n".join(bad), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
