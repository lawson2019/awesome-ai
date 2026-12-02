#!/usr/bin/env python3
"""构建 awesome-ai 静态站（v2）。

输入：data/*.json（人工维护）+ data/meta.json（抓取）+ data/history.json（star 快照）
输出：dist/（可直接部署到 GitHub Pages）

用法：
    python3 scripts/build.py            # 本地构建，base 为空
    BASE_PATH=/awesome-ai python3 scripts/build.py
"""
from __future__ import annotations

import json
import os
import shutil
from datetime import date, datetime, timedelta
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from taxonomy import HOST_LABEL, SCENES, SCENE_DESC, SUBS, SUB_ICON, TYPES, normalize

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SITE = ROOT / "site"
DIST = ROOT / "dist"
CACHE_LOGOS = ROOT / ".cache" / "logos"

BASE = os.environ.get("BASE_PATH", "").rstrip("/")
SITE_URL = os.environ.get("SITE_URL", "https://example.github.io").rstrip("/")

HIGH_STAR = 10000
TOP_N = 30


def lic_label(v) -> str:
    if not v or v == "NOASSERTION":
        return "未标注"
    if v.lower() == "other":
        return "自定义"
    return v


def stars_short(n) -> str:
    if not n:
        return "—"
    n = int(n)
    if n >= 1_000_000:
        return f"{n/1_000_000:.1f}M".replace(".0M", "M")
    if n >= 100_000:
        return f"{n/1000:.0f}k"
    if n >= 10_000:
        return f"{n/1000:.1f}k"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def delta_label(n) -> str:
    if n is None:
        return ""
    sign = "+" if n > 0 else ""
    if abs(n) >= 1000:
        return f"{sign}{n/1000:.1f}k"
    return f"{sign}{n}"


def load_history() -> list[dict]:
    path = DATA / "history.json"
    if not path.exists():
        return []
    payload = json.loads(path.read_text(encoding="utf-8"))
    snaps = payload.get("snapshots", [])
    snaps.sort(key=lambda s: s["date"])
    return snaps


def baseline(snaps: list[dict], generated: str, span: int) -> dict[str, int] | None:
    """取「span 天前或更早」的最近一份快照。"""
    target = datetime.fromisoformat(generated).date() - timedelta(days=span)
    past = [s for s in snaps if datetime.fromisoformat(s["date"]).date() <= target]
    return past[-1]["stars"] if past else None


def load() -> tuple[list[dict], dict, str, list[dict]]:
    meta_path = DATA / "meta.json"
    meta, generated = {}, date.today().isoformat()
    if meta_path.exists():
        payload = json.loads(meta_path.read_text(encoding="utf-8"))
        meta = payload.get("repos", {})
        declared = payload.get("count")
        if declared is not None and int(declared) != len(meta):
            raise SystemExit(f"meta count mismatch: declared={declared}, repos={len(meta)}")
        generated = payload.get("generated_at", generated)

    today = datetime.fromisoformat(generated).date()
    snaps = load_history()
    base1 = baseline(snaps, generated, 1) or {}
    base7 = baseline(snaps, generated, 7) or {}
    base30 = baseline(snaps, generated, 30) or {}

    rows: list[dict] = []
    for path in sorted(DATA.glob("*.json")):
        if path.name in {"meta.json", "history.json"}:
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
            etype, sub = normalize(item)
            row = dict(item)
            is_hf = item.get("source") == "hf"
            stars = None if is_hf else m.get("stars")
            likes = m.get("likes") if is_hf else None
            downloads = m.get("downloads") if is_hf else None
            row.update(
                type=etype, sub=sub, scene=item.get("scene") or "工作与生活", fresh=(age <= 30),
                stars=stars,
                likes=likes,
                downloads=downloads,
                source="hf" if is_hf else "github",
                metric_icon="♥" if is_hf else "★",
                metric_value=(likes if is_hf else stars),
                metric_label="likes" if is_hf else "stars",
                updated=updated,
                license=lic,
                age=age,
                host_label=HOST_LABEL.get(item.get("host", ""), "—"),
                repo_url=f"https://huggingface.co/{item['repo']}" if is_hf else f"https://github.com/{item['repo']}",
                verified=item.get("verified", generated),
                owner=item["repo"].split("/")[0],
            )
            row["logo"] = f"assets/logos/{row['owner'].lower()}.png"
            row["has_logo"] = (CACHE_LOGOS / f"{row['owner'].lower()}.png").exists()
            if not updated:
                row["date_short"] = "—"
            elif age > 180:
                row["date_short"] = updated[:7]
            else:
                row["date_short"] = updated[5:]
            row["d1"] = (row["stars"] - base1[row["repo"]]) if (row["stars"] is not None and row["repo"] in base1) else None
            row["d7"] = (row["stars"] - base7[row["repo"]]) if (row["stars"] is not None and row["repo"] in base7) else None
            row["d30"] = (row["stars"] - base30[row["repo"]]) if (row["stars"] is not None and row["repo"] in base30) else None
            row["search"] = " ".join(
                [row["name"], row.get("zh", ""), row.get("summary", ""), row.get("notes", ""),
                 row.get("type", ""), row.get("sub", ""), row.get("scene", ""), row.get("repo", ""),
                 " ".join(row.get("tags", []))]
            ).lower().replace('"', " ")
            rows.append(row)

    known = {r["repo"] for r in rows}
    missing = known - set(meta)
    stale = set(meta) - known
    if missing or stale:
        detail = f"missing={sorted(missing)[:5]}, stale={sorted(stale)[:5]}"
        raise SystemExit(f"meta entries mismatch: entries={len(rows)}, meta={len(meta)}; {detail}")

    # 单仓库粒度：用 meta 里上一份快照算单条增量（d7/d30 由 history 提供时更准）
    rows.sort(key=lambda r: -(r.get("metric_value") or 0))
    return rows, meta, generated, snaps


def bars(items, color_map=None):
    total = sum(v for _, v in items)
    peak = max((v for _, v in items), default=1)
    return [{
        "label": label,
        "value": value,
        "pct": round(value / peak * 100, 1) if peak else 0,
        "color": (color_map or {}).get(label, "#b8f45f"),
        "share": round(value / total * 100, 1) if total else 0,
    } for label, value in items]


def main() -> int:
    rows, meta, generated, snaps = load()
    if not rows:
        raise SystemExit("no data")

    total = len(rows)
    by_id = {r["id"]: r for r in rows}

    type_counts = {t: sum(1 for r in rows if r["type"] == t) for t in TYPES}
    sub_counts = {t: {s: sum(1 for r in rows if r["type"] == t and r["sub"] == s) for s in SUBS[t]} for t in TYPES}
    scene_counts = {s: sum(1 for r in rows if r["scene"] == s) for s in SCENES}
    fresh_count = sum(1 for r in rows if r["fresh"])
    activity = [
        ("近 30 天有提交", sum(1 for r in rows if r["age"] <= 30)),
        ("30–180 天", sum(1 for r in rows if 30 < r["age"] <= 180)),
        ("半年以上", sum(1 for r in rows if r["age"] > 180)),
    ]
    high_star = sum(1 for r in rows if (r.get("stars") or 0) >= HIGH_STAR)

    # 榜单：按近 1 / 7 / 30 天 star 增量
    ranks = {"d1": [], "d7": [], "d30": []}
    for span in (1, 7, 30):
        key = f"d{span}"
        pool = [r for r in rows if (r.get(key) or 0) > 0]
        pool.sort(key=lambda x: -(x.get(key) or 0))
        ranks[key] = pool[:TOP_N]

    trend_ids = {r["id"] for group in ranks.values() for r in group}
    for r in rows:
        r["trend"] = r["id"] in trend_ids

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
    env.filters["delta"] = delta_label

    repo = os.environ.get("GITHUB_REPOSITORY", "lawson2019/awesome-ai")
    common = dict(
        base=BASE,
        site_url=SITE_URL,
        repo_url=f"https://github.com/{repo}",
        repo_name=repo,
        generated_at=generated,
        total=total,
        types=TYPES,
        subs=SUBS,
        sub_icon=SUB_ICON,
        type_counts=type_counts,
        sub_counts=sub_counts,
        scenes=SCENES,
        scene_desc=SCENE_DESC,
        scene_counts=scene_counts,
        fresh_count=fresh_count,
        high_star=high_star,
        high_star_line=HIGH_STAR // 1000,
        trend_count=len(trend_ids),
        ranks=ranks,
        has_history=bool(snaps),
        history_days=len(snaps),
        history_from=snaps[0]["date"] if snaps else "",
    )

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    shutil.copytree(ROOT / "assets", DIST / "assets")
    if CACHE_LOGOS.exists():
        shutil.copytree(CACHE_LOGOS, DIST / "assets" / "logos")
    (DIST / ".nojekyll").write_text("", encoding="utf-8")

    def write(path: str, html: str):
        target = DIST / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html, encoding="utf-8")

    tpl = env.get_template("index.html")
    write("index.html", tpl.render(**common, nav="index", page_path="/", entries=rows))

    tpl = env.get_template("entry.html")
    for r in rows:
        pool = [x for x in rows if x["id"] != r["id"] and x["sub"] == r["sub"]]
        if len(pool) < 3:
            pool += [x for x in rows if x["id"] != r["id"] and x["type"] == r["type"] and x not in pool]
        pool.sort(key=lambda x: -(x.get("metric_value") or 0))
        related = pool[:3]
        write(
            f"entry/{r['id']}/index.html",
            tpl.render(**common, nav="index", page_path=f"/entry/{r['id']}/", e=r, related=related),
        )

    lic_counts: dict[str, int] = {}
    for r in rows:
        lic_counts[r["license"]] = lic_counts.get(r["license"], 0) + 1
    top = sorted(rows, key=lambda r: -(r.get("metric_value") or 0))[:12]

    tpl = env.get_template("stats.html")
    write(
        "stats/index.html",
        tpl.render(
            **common, nav="stats", page_path="/stats/",
            total_stars=sum(r.get("stars") or 0 for r in rows),
            fresh=sum(1 for r in rows if r["age"] <= 30),
            type_bars=bars([(t, type_counts[t]) for t in TYPES if type_counts[t]]),
            scene_bars=bars([(sc, scene_counts[sc]) for sc in SCENES if scene_counts[sc]]),
            activity_bars=bars(activity, color_map={"近 30 天有提交": "#b8f45f", "30–180 天": "#5ee7ff", "半年以上": "#ffc857"}),
            license_bars=bars([(lic_label(k), v) for k, v in sorted(lic_counts.items(), key=lambda kv: -kv[1])[:8]]),
            top_bars=bars([(r["name"], r["stars"] or 0) for r in top]),
        ),
    )

    tpl = env.get_template("404.html")
    write("404.html", tpl.render(**common, nav="index", page_path="/404.html"))

    tpl = env.get_template("about.html")
    write("about/index.html", tpl.render(**common, nav="about", page_path="/about/"))

    api = [{k: v for k, v in r.items() if k not in {"search"}} for r in rows]
    (DIST / "data").mkdir(exist_ok=True)
    (DIST / "data" / "entries.json").write_text(
        json.dumps({"generated_at": generated, "count": total, "entries": api}, ensure_ascii=False, indent=1),
        encoding="utf-8",
    )

    urls = ["/", "/stats/", "/about/"] + [f"/entry/{r['id']}/" for r in rows]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sitemap.append(f"<url><loc>{SITE_URL}{BASE}{u}</loc><lastmod>{generated}</lastmod></url>")
    sitemap.append("</urlset>")
    (DIST / "sitemap.xml").write_text("\n".join(sitemap), encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}{BASE}/sitemap.xml\n",
                                     encoding="utf-8")

    print(f"built {total} entries -> dist/ ({sum(1 for p in DIST.rglob('*') if p.is_file())} files)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
