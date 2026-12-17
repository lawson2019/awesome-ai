#!/usr/bin/env python3
"""抓取 Hugging Face 元数据（likes / downloads / 最后更新 / 许可 / 命名空间），写入 meta.json。

命名空间探测：先查 `/api/models/<repo>`；命中按模型处理。
若返回 401/403（gated）或 404（不存在），再探 `/api/datasets/<repo>`，
命中则记 `kind: "dataset"`，构建期生成 `/datasets/<repo>` 链接，避免数据集被
错误拼成模型路径（huggingface.co/<repo> 会 401/404）。

只用标准库，便于在 GitHub Actions 里直接跑；单条失败不中断整体，失败项记 `error`。

默认刷新全部 HF 条目（约 130 条，8 并发十几秒跑完）；抓取失败时保留上一次的有效值，
不会用 null / error 覆盖已有数据。`--incremental` 只补缺失或带 error 的条目。
"""
from __future__ import annotations

import json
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
TIMEOUT = 25
RETRIES = 3
CN_TZ = timezone(timedelta(hours=8))


def today_cn() -> str:
    return datetime.now(CN_TZ).strftime("%Y-%m-%d")


def api(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.read().decode("utf-8", "ignore")


def _pack(d: dict, repo: str, kind: str, error: str | None = None) -> dict:
    tags = d.get("tags", []) if isinstance(d, dict) else []
    lic = next((t.split(":", 1)[1] for t in tags if t.startswith("license:")), "")
    return {
        "repo": repo,
        "source": "hf",
        "kind": kind,
        "likes": d.get("likes") if isinstance(d, dict) else None,
        "downloads": d.get("downloads") if isinstance(d, dict) else None,
        "updated": (d.get("lastModified") or "")[:10] or None,
        "license": lic or "NOASSERTION",
        "error": error,
    }


def _probe(kind_path: str, repo: str) -> dict:
    d = json.loads(api(f"https://huggingface.co/api/{kind_path}/{repo}"))
    return _pack(d, repo, "dataset" if kind_path == "datasets" else "model")


def fetch_one(repo: str) -> dict:
    for attempt in range(RETRIES):
        try:
            return _probe("models", repo)
        except urllib.error.HTTPError as e:
            # 模型命名空间拿不到（gated / 不存在）：再探数据集命名空间
            if e.code in (401, 403, 404):
                try:
                    return _probe("datasets", repo)
                except Exception:
                    if e.code in (401, 403):
                        return {"repo": repo, "source": "hf", "kind": "model",
                                "likes": None, "downloads": None, "updated": None,
                                "license": "NOASSERTION", "error": f"gated/{e.code}"}
                    return {"repo": repo, "source": "hf", "kind": "model",
                            "likes": None, "downloads": None, "updated": None,
                            "license": "", "error": "404"}
            time.sleep(1.5 * (attempt + 1))
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    return {"repo": repo, "source": "hf", "kind": "model",
            "likes": None, "downloads": None, "updated": None,
            "license": "", "error": "failed"}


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

    incremental = "--incremental" in sys.argv
    meta_path = DATA / "meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    have = meta.get("repos", {})
    if incremental:
        targets = [r for r in repos if r not in have or have[r].get("source") != "hf" or have[r].get("error")]
    else:
        targets = repos
    print(f"hf repos={len(repos)} refresh={len(targets)} mode={'incremental' if incremental else 'all'}",
          file=sys.stderr)
    failed: list[str] = []
    with ThreadPoolExecutor(max_workers=8) as pool:
        for row in pool.map(fetch_one, targets):
            repo = row["repo"]
            prev = have.get(repo)
            if row.get("error") and isinstance(prev, dict) and not prev.get("error") and prev.get("likes") is not None:
                # 抓取失败：保留上次有效值，不让一个 502 把 likes / downloads 清零
                failed.append(repo)
                continue
            have[repo] = row
            if row.get("error"):
                failed.append(repo)
            print(f"{repo} [{row.get('kind')}] {row.get('likes')} {row.get('downloads')} {row.get('error', '')}",
                  file=sys.stderr)
    if failed:
        print("failed:", ", ".join(failed[:20]), file=sys.stderr)
    meta["repos"] = have
    meta["count"] = len(have)
    meta["generated_at"] = today_cn()
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"done count={len(have)} failed={len(failed)}", file=sys.stderr)
    # 退出码保持 0：抓取失败不阻塞部署，构建会用上一次的 meta.json
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
