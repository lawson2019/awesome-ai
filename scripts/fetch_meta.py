#!/usr/bin/env python3
"""抓取 GitHub 元数据（star / 最后提交 / 许可），写入 data/meta.json。

只用标准库，方便在 GitHub Actions 里直接跑。
数据源是仓库公开页面与 commits atom feed，不消耗 API 配额。
并发数可用环境变量 META_WORKERS 调整（默认 16：1600+ 仓库本地实测约 5 分钟，
4 并发要 20 分钟以上，会被 CI 的 timeout 悄悄截断成「零刷新」）。
单仓库抓取失败时保留上一次的有效记录，不会用空值覆盖。
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
UA = "Mozilla/5.0 (compatible; awesome-ai-index/1.0)"
WORKERS = max(1, int(os.environ.get("META_WORKERS", "16")))
CN_TZ = timezone(timedelta(hours=8))


def today_cn() -> str:
    """按北京时间取日期，避免 UTC 跑批时 generated_at 与用户本地日期差一天。"""
    return datetime.now(CN_TZ).strftime("%Y-%m-%d")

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

    old_meta: dict = {}
    if (DATA / "meta.json").exists():
        try:
            old_meta = json.loads((DATA / "meta.json").read_text(encoding="utf-8")).get("repos", {})
            if not isinstance(old_meta, dict):
                old_meta = {}
        except Exception:
            old_meta = {}
    # 保留 HF 条目的元数据（由 fetch_hf.py 维护）
    meta = {k: v for k, v in old_meta.items() if v.get("source") == "hf"}

    failures: list[str] = []
    stale_kept = 0
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for i, row in enumerate(pool.map(fetch_one, repos), 1):
            prev = old_meta.get(row["repo"])
            has_prev = isinstance(prev, dict) and prev.get("stars") is not None
            if (row.get("error") or row.get("stars") is None) and has_prev:
                # 抓取失败 / 页面改版没解析出 star：沿用上一次的有效记录，别把 1700 多条 star 写成 null
                meta[row["repo"]] = prev
                stale_kept += 1
                failures.append(row["repo"])
                flag = "~"
            else:
                if not row.get("error") and has_prev:
                    if row.get("license") in ("", "NOASSERTION") and prev.get("license") not in (None, "", "NOASSERTION"):
                        row["license"] = prev["license"]
                    if row.get("updated") is None and prev.get("updated"):
                        row["updated"] = prev["updated"]
                meta[row["repo"]] = row
                if row.get("error") or row.get("stars") is None:
                    failures.append(row["repo"])
                flag = "!" if (row.get("error") or row.get("stars") is None) else " "
            print(f"{flag} [{i}/{len(repos)}] {row['repo']} {row.get('stars')} {row.get('updated')} {row.get('license')}",
                  file=sys.stderr)

    # 清掉已删除条目遗留的幽灵记录，保证 meta 与 data 一一对应
    valid = all_repos
    meta = {k: v for k, v in meta.items() if k in valid}
    out = {
        "generated_at": today_cn(),
        "count": len(meta),
        "repos": meta,
    }
    (DATA / "meta.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"done. workers={WORKERS} refreshed={len(repos) - len(failures)} failed={len(failures)} stale_kept={stale_kept}",
          file=sys.stderr)
    if failures:
        print("\n".join(failures[:20]), file=sys.stderr)
    if len(failures) and len(failures) >= len(repos) * 0.5:
        # 超过一半失败说明网络/反爬整体异常，写个明确标记让 CI 摘要可见
        print("WARN: more than half of repos failed to refresh", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
