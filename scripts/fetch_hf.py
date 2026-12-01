#!/usr/bin/env python3
"""抓取 Hugging Face 模型元数据（likes / downloads / 最后更新 / 许可），写入 meta.json。"""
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


def api(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "ignore")


def fetch_one(repo: str) -> dict:
    for attempt in range(3):
        try:
            d = json.loads(api(f"https://huggingface.co/api/models/{repo}"))
            tags = d.get("tags", [])
            lic = next((t.split(":", 1)[1] for t in tags if t.startswith("license:")), "")
            return {
                "repo": repo, "source": "hf",
                "likes": d.get("likes"), "downloads": d.get("downloads"),
                "updated": (d.get("lastModified") or "")[:10] or None,
                "license": lic or "NOASSERTION",
            }
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                return {"repo": repo, "source": "hf", "likes": None, "downloads": None,
                        "updated": None, "license": "NOASSERTION", "error": f"gated/{e.code}"}
            if e.code == 404:
                return {"repo": repo, "source": "hf", "likes": None, "downloads": None,
                        "updated": None, "license": "", "error": "404"}
            time.sleep(1.5 * (attempt + 1))
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    return {"repo": repo, "source": "hf", "likes": None, "downloads": None,
            "updated": None, "license": "", "error": "failed"}


def main() -> int:
    entries = []
    for path in sorted(DATA.glob("*.json")):
        if path.name in {"meta.json", "history.json"}:
            continue
        rows = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(rows, list):
            entries.extend(r for r in rows if isinstance(r, dict) and r.get("repo") and r.get("source") == "hf")
    repos = sorted({e["repo"] for e in entries})
    if not repos:
        print("no hf entries", file=sys.stderr)
        return 0

    meta_path = DATA / "meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    have = meta.get("repos", {})
    missing = [r for r in repos if r not in have or have[r].get("source") != "hf" or have[r].get("error")]
    print(f"hf repos={len(repos)} missing={len(missing)}", file=sys.stderr)
    with ThreadPoolExecutor(max_workers=8) as pool:
        for row in pool.map(fetch_one, missing):
            have[row["repo"]] = row
            print(f"{row['repo']} {row.get('likes')} {row.get('downloads')} {row.get('error','')}", file=sys.stderr)
    failed = [r for r in missing if have.get(r, {}).get("error")]
    meta["repos"] = have
    meta["count"] = len(have)
    meta["generated_at"] = time.strftime("%Y-%m-%d")
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"done count={len(have)} failed={len(failed)}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
