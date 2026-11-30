#!/usr/bin/env python3
"""构建 awesome-ai 静态站。

输入：data/*.json（人工维护）+ data/meta.json（脚本抓取）
输出：dist/（可直接部署到 GitHub Pages）

用法：
    python3 scripts/build.py            # 本地构建，base 为空
    BASE_PATH=/awesome-ai python3 scripts/build.py
"""
from __future__ import annotations

import json
import os
import shutil
from datetime import date, datetime
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SITE = ROOT / "site"
DIST = ROOT / "dist"

BASE = os.environ.get("BASE_PATH", "").rstrip("/")
SITE_URL = os.environ.get("SITE_URL", "https://example.github.io").rstrip("/")

TYPES = ["模型", "Agent", "MCP", "Skill", "推理部署", "检索增强", "训练微调", "评测观测", "多模态", "清单"]
SCENES = ["写代码", "搭 Agent", "接工具", "跑模型", "做检索", "学方法"]
TIER_ORDER = {"S": 0, "A": 1, "watch": 2, "archive": 3}
HOST_LABEL = {"yes": "可自托管", "partial": "部分自托管", "no": "仅云端"}
TIER_LABEL = {"S": "S", "A": "A", "watch": "W", "archive": "Z"}
BAR = "#b8f45f"
TIER_COLOR = {"S": "#ffc857", "A": "#b8f45f", "W": "#5ee7ff", "Z": "#6b7089"}


def lic_label(v) -> str:
    return "未标注" if not v or v == "NOASSERTION" else v


def stars_short(n) -> str:
    if not n:
        return "—"
    n = int(n)
    if n >= 1_000_000:
        v = n / 1_000_000
        return f"{v:.2f}M".replace(".00M", "M").replace("0M", "M") if v < 10 else f"{v:.1f}M"
    if n >= 100_000:
        return f"{n/1000:.0f}k"
    if n >= 10_000:
        return f"{n/1000:.1f}k"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def load() -> list[dict]:
    meta_path = DATA / "meta.json"
    meta = {}
    generated = date.today().isoformat()
    if meta_path.exists():
        payload = json.loads(meta_path.read_text(encoding="utf-8"))
        meta = payload.get("repos", {})
        generated = payload.get("generated_at", generated)

    today = datetime.fromisoformat(generated).date()
    rows: list[dict] = []
    for path in sorted(DATA.glob("*.json")):
        if path.name == "meta.json":
            continue
        for item in json.loads(path.read_text(encoding="utf-8")):
            m = meta.get(item["repo"], {})
            lic = (m.get("license") or "").strip()
            if lic.lower() in {"", "unknown", "not identifiable by github", "not specified", "not found"}:
                lic = "NOASSERTION"
            updated = m.get("updated")
            try:
                age = (today - datetime.fromisoformat(updated).date()).days if updated else 9999
            except ValueError:
                age = 9999
            row = dict(item)
            row.update(
                stars=m.get("stars"),
                updated=updated,
                license=lic,
                age=age,
                host_label=HOST_LABEL.get(item.get("host", ""), "—"),
                repo_url=f"https://github.com/{item['repo']}",
                verified=item.get("verified", generated),
            )
            if not updated:
                row["date_short"] = "—"
            elif age > 180:
                row["date_short"] = updated[:7]
            else:
                row["date_short"] = updated[5:]
            row["search"] = " ".join(
                [row["name"], row.get("zh", ""), row.get("summary", ""), row.get("notes", ""),
                 row.get("type", ""), row.get("scene", ""), row.get("repo", ""),
                 " ".join(row.get("tags", []))]
            ).lower().replace('"', " ")
            rows.append(row)

    rows.sort(key=lambda r: (TIER_ORDER.get(r["tier"], 9), -(r.get("stars") or 0)))
    return rows


def bars(items, label_key, max_value=None, color_map=None):
    total = sum(v for _, v in items)
    peak = max_value or max((v for _, v in items), default=1)
    out = []
    for i, (label, value) in enumerate(items):
        out.append({
            "label": label,
            "value": value,
            "pct": round(value / peak * 100, 1) if peak else 0,
            "color": (color_map or {}).get(label, BAR),
            "share": round(value / total * 100, 1) if total else 0,
        })
    return out


def main() -> int:
    rows = load()
    if not rows:
        raise SystemExit("no data")

    generated = "2026-11-30"
    meta_path = DATA / "meta.json"
    if meta_path.exists():
        generated = json.loads(meta_path.read_text(encoding="utf-8")).get("generated_at", generated)

    by_id = {r["id"]: r for r in rows}
    total = len(rows)

    type_counts = {t: sum(1 for r in rows if r["type"] == t) for t in TYPES}
    scene_counts = {s: sum(1 for r in rows if r["scene"] == s) for s in SCENES}
    s_count = sum(1 for r in rows if r["tier"] == "S")

    ages = sorted(r["age"] for r in rows if r["age"] < 9999)
    median_age = ages[len(ages) // 2] if ages else 0

    for r in rows:
        alts = []
        for repo in r.get("alt", []):
            match = next((x for x in rows if x["repo"] == repo), None)
            if match:
                alts.append({"id": match["id"], "name": match["name"]})
        r["alts"] = alts
        r["license_label"] = lic_label(r.get("license"))

    env = Environment(
        loader=FileSystemLoader(str(SITE / "templates")),
        autoescape=select_autoescape(["html"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.filters["stars_short"] = stars_short
    env.filters["lic_label"] = lic_label

    repo = os.environ.get("GITHUB_REPOSITORY", "yourname/awesome-ai")
    common = dict(
        base=BASE,
        site_url=SITE_URL,
        repo_url=f"https://github.com/{repo}",
        repo_name=repo,
        generated_at=generated,
        total=total,
        types=TYPES,
        scenes=SCENES,
        type_counts=type_counts,
        scene_counts=scene_counts,
        s_count=s_count,
    )

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    shutil.copytree(ROOT / "assets", DIST / "assets")
    (DIST / ".nojekyll").write_text("", encoding="utf-8")

    def write(path: str, html: str):
        target = DIST / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html, encoding="utf-8")

    # 目录页
    tpl = env.get_template("index.html")
    write("index.html", tpl.render(**common, nav="index", page_path="/", entries=rows))

    # 详情页
    tpl = env.get_template("entry.html")
    for r in rows:
        siblings = [x for x in rows if x["scene"] == r["scene"] and x["id"] != r["id"]][:7]
        pool = [x for x in rows if x["id"] != r["id"] and x["scene"] == r["scene"]]
        pool.sort(key=lambda x: (x["type"] == r["type"], -(x.get("stars") or 0)))
        related = pool[:3]
        write(
            f"entry/{r['id']}/index.html",
            tpl.render(**common, nav="index", page_path=f"/entry/{r['id']}/",
                       e=r, siblings=siblings, related=related),
        )

    # 数据面板
    type_bars = bars([(t, type_counts[t]) for t in TYPES if type_counts[t]], "type")
    lic_counts: dict[str, int] = {}
    for r in rows:
        lic_counts[r["license"]] = lic_counts.get(r["license"], 0) + 1
    license_bars = bars(sorted(lic_counts.items(), key=lambda kv: -kv[1])[:8], "license")
    tier_counts = {k: sum(1 for r in rows if r["tier"] == k) for k in ["S", "A", "watch", "archive"]}
    tier_bars = bars([(TIER_LABEL[k], tier_counts[k]) for k in ["S", "A", "watch", "archive"] if tier_counts[k]],
                     "tier", color_map=TIER_COLOR)
    scene_bars = bars([(s, scene_counts[s]) for s in SCENES if scene_counts[s]], "scene")
    top = sorted(rows, key=lambda r: -(r.get("stars") or 0))[:12]
    top_bars = bars([(r["name"], r["stars"] or 0) for r in top], "top")

    tpl = env.get_template("stats.html")
    write(
        "stats/index.html",
        tpl.render(
            **common, nav="stats", page_path="/stats/",
            total_stars=sum(r.get("stars") or 0 for r in rows),
            fresh=sum(1 for r in rows if r["age"] <= 30),
            median_age=median_age,
            type_bars=type_bars, license_bars=license_bars,
            tier_bars=tier_bars, scene_bars=scene_bars, top_bars=top_bars,
        ),
    )

    # 404
    tpl = env.get_template("404.html")
    write("404.html", tpl.render(**common, nav="index", page_path="/404.html"))

    # 关于
    tpl = env.get_template("about.html")
    write("about/index.html", tpl.render(**common, nav="about", page_path="/about/"))

    # 数据接口
    api = [{k: v for k, v in r.items() if k not in {"search"}} for r in rows]
    (DIST / "data").mkdir(exist_ok=True)
    (DIST / "data" / "entries.json").write_text(
        json.dumps({"generated_at": generated, "count": total, "entries": api}, ensure_ascii=False, indent=1),
        encoding="utf-8",
    )

    # sitemap / robots / favicon
    urls = ["/", "/stats/", "/about/"] + [f"/entry/{r['id']}/" for r in rows]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sitemap.append(f"<url><loc>{SITE_URL}{BASE}{u}</loc><lastmod>{generated}</lastmod></url>")
    sitemap.append("</urlset>")
    (DIST / "sitemap.xml").write_text("\n".join(sitemap), encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}{BASE}/sitemap.xml\n",
                                     encoding="utf-8")

    print(f"built {total} entries -> dist/ ({sum(1 for _ in DIST.rglob('*'))} files)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
