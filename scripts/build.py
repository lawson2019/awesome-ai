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
from email.utils import formatdate
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

from jinja2 import Environment, FileSystemLoader, select_autoescape

from taxonomy import (
    EN_DOCLANG, EN_HOST, EN_SCENE, EN_SUB, EN_TYPE,
    HOST_LABEL, SCENES, SCENE_DESC, SUBS, SUB_ICON, TYPES, normalize,
    normalize_license,
)

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SITE = ROOT / "site"
DIST = ROOT / "dist"
CACHE_LOGOS = ROOT / ".cache" / "logos"

BASE = os.environ.get("BASE_PATH", "").rstrip("/")
SITE_URL = os.environ.get("SITE_URL", "https://example.github.io").rstrip("/")

HIGH_STAR = 10000
TOP_N = 30
APP_VERSION = 16
FEED_N = 30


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


PERMISSIVE = {"mit", "apache-2.0", "bsd-2-clause", "bsd-3-clause", "isc", "cc0-1.0",
              "unlicense", "bsl-1.0", "zlib", "postgresql", "wtfpl"}
COPYLEFT = {"agpl-3.0", "gpl-3.0", "gpl-2.0", "lgpl-3.0", "lgpl-2.1", "mpl-2.0", "epl-2.0", "cpl-1.0"}


def lic_category(v: str | None) -> str:
    """许可的选型语义：宽松 / 传染性 / 非商用 / 待查。只做粗分类，不替代法律判断。"""
    s = (v or "").strip().lower()
    if not s or s in {"noassertion", "other", "unknown"}:
        return "unknown"
    if "nc" in s.split("-") or "noncommercial" in s:
        return "nc"
    if s in COPYLEFT:
        return "copyleft"
    if s in PERMISSIVE:
        return "permissive"
    return "unknown"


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


MAX_EXTRA_TYPES = 2
MAX_EXTRA_SUBS = 2
MAX_EXTRA_SCENES = 1


def memberships(item: dict, etype: str, sub: str, scene: str) -> tuple[list[str], list[dict], list[str]]:
    """主分类 + 可选次归属，校验后返回完整的多归属数组（主分类永远在第一位）。

    源数据里的次归属写在条目的 `also` 字段：
        "also": {"types": ["生成媒体"], "subs": [["生成媒体", "图像生成"]], "scenes": []}
    主分类不写进 also；构建时组合，保证「主分类也在数组里」且无重复。
    """
    eid = item["id"]
    also = item.get("also") or {}
    if not isinstance(also, dict):
        raise SystemExit(f"{eid}: `also` must be an object")

    types = [etype]
    for t in also.get("types") or []:
        if t not in TYPES:
            raise SystemExit(f"{eid}: unknown also type `{t}`")
        if t not in types:
            types.append(t)

    subs = [{"type": etype, "sub": sub}]
    for pair in also.get("subs") or []:
        if not isinstance(pair, (list, tuple)) or len(pair) != 2:
            raise SystemExit(f"{eid}: also.subs entries must be [type, sub]")
        t, s = pair
        if t not in TYPES or s not in SUBS.get(t, []):
            raise SystemExit(f"{eid}: unknown also sub `{t}/{s}`")
        if not any(x["type"] == t and x["sub"] == s for x in subs):
            subs.append({"type": t, "sub": s})

    scenes = [scene]
    for s in also.get("scenes") or []:
        if s not in SCENES:
            raise SystemExit(f"{eid}: unknown also scene `{s}`")
        if s not in scenes:
            scenes.append(s)

    if len(types) > 1 + MAX_EXTRA_TYPES:
        raise SystemExit(f"{eid}: too many types ({len(types)})")
    if len(subs) > 1 + MAX_EXTRA_SUBS:
        raise SystemExit(f"{eid}: too many subs ({len(subs)})")
    if len(scenes) > 1 + MAX_EXTRA_SCENES:
        raise SystemExit(f"{eid}: too many scenes ({len(scenes)})")

    type_set = set(types)
    for pair in subs:
        if pair["type"] not in type_set:
            raise SystemExit(f"{eid}: sub `{pair['type']}/{pair['sub']}` needs its type in `types`")
    return types, subs, scenes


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
            scene = item.get("scene") or "工作与生活"
            if scene not in SCENES:
                scene = "工作与生活"
            types, subs, scenes = memberships(item, etype, sub, scene)
            row = dict(item)
            is_hf = item.get("source") == "hf"
            stars = None if is_hf else m.get("stars")
            likes = m.get("likes") if is_hf else None
            downloads = m.get("downloads") if is_hf else None
            archived = bool(m.get("archived") or item.get("archived"))
            is_dataset = m.get("kind") == "dataset"
            hf_url = (f"https://huggingface.co/datasets/{item['repo']}" if is_dataset
                      else f"https://huggingface.co/{item['repo']}")
            row.update(
                type=etype, sub=sub, scene=scene, types=types, subs=subs, scenes=scenes,
                extra_types=len(types) - 1, extra_subs=len(subs) - 1, extra_scenes=len(scenes) - 1,
                multi=(len(types) + len(subs) + len(scenes)) > 3,
                fresh=(age <= 30),
                hist_ref=(age > 365 or archived),
                archived=archived,
                stars=stars,
                likes=likes,
                downloads=downloads,
                source="hf" if is_hf else "github",
                metric_icon="♥" if is_hf else "★",
                metric_value=(likes if is_hf else stars),
                metric_label="likes" if is_hf else "stars",
                updated=updated,
                license=lic,
                lic_norm=normalize_license(lic),
                lic_cat=lic_category(lic),
                age=age,
                host_label=HOST_LABEL.get(item.get("host", ""), "—"),
                repo_url=hf_url if is_hf else f"https://github.com/{item['repo']}",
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


def bars(items, color_map=None, cat=None):
    total = sum(v for _, v in items)
    peak = max((v for _, v in items), default=1)
    return [{
        "label": label,
        "cat": cat,
        "value": value,
        "pct": round(value / peak * 100, 1) if peak else 0,
        "color": (color_map or {}).get(label, "#b8f45f"),
        "share": round(value / total * 100, 1) if total else 0,
    } for label, value in items]


def cohort_metrics(rows: list[dict]) -> dict[str, dict]:
    """同类坐标：只用真实抓取值算中位数、百分位与「前 5 名」条形。

    GitHub 用 stars、HF 用 likes，两个口径分开算，绝不混在同一根轴上。
    """
    import statistics

    gh = [r for r in rows if r["stars"] is not None]
    median_all = statistics.median([r["stars"] for r in gh]) if gh else 0
    out: dict[str, dict] = {}
    for r in rows:
        hf = r["stars"] is None
        key = "likes" if hf else "stars"
        value = r["likes"] if hf else r["stars"]
        universe = [x for x in rows if (x["stars"] is None) == hf]
        pool_sub = [x for x in universe if x["sub"] == r["sub"]]
        pool_type = [x for x in universe if x["type"] == r["type"]]

        def pct(pool):
            if value is None or len(pool) < 3:
                return None
            below = sum(1 for x in pool if (x[key] or 0) < value)
            return round(below / len(pool) * 100, 1)

        peers = []
        if len(pool_sub) >= 3 and value is not None:
            ranked = sorted(pool_sub, key=lambda x: -(x[key] or 0))[:5]
            if all(x["id"] != r["id"] for x in ranked):
                ranked = ranked[:4] + [r]
            peer_max = max((x[key] or 0) for x in ranked) or 1
            peers = [{
                "id": x["id"], "name": x["name"], "value": x[key],
                "pct": round((x[key] or 0) / peer_max * 100, 1),
                "self": x["id"] == r["id"],
            } for x in ranked]

        out[r["id"]] = {
            "cohort_key": key,
            "n_sub": len(pool_sub),
            "n_type": len(pool_type),
            "median_sub": statistics.median([x[key] or 0 for x in pool_sub]) if pool_sub else None,
            "pct_sub": pct(pool_sub),
            "pct_type": pct(pool_type),
            "peers": peers,
            "stale_high": bool(r["stars"] is not None and r["age"] > 365 and r["stars"] >= median_all),
            "median_all": median_all,
        }
    return out


def main() -> int:
    rows, meta, generated, snaps = load()
    if not rows:
        raise SystemExit("no data")

    total = len(rows)
    by_id = {r["id"]: r for r in rows}

    # 计数口径：分类归属数（一个项目可计入多个分类），total 仍是项目数。
    type_counts = {t: sum(1 for r in rows if t in r["types"]) for t in TYPES}
    sub_counts = {
        t: {s: sum(1 for r in rows if any(x["type"] == t and x["sub"] == s for x in r["subs"])) for s in SUBS[t]}
        for t in TYPES
    }
    scene_counts = {s: sum(1 for r in rows if s in r["scenes"]) for s in SCENES}
    membership_total = sum(len(r["types"]) for r in rows)
    membership_subs = sum(len(r["subs"]) for r in rows)
    membership_scenes = sum(len(r["scenes"]) for r in rows)
    multi_count = sum(1 for r in rows if r["multi"])
    fresh_count = sum(1 for r in rows if r["fresh"])
    activity = [
        ("近 30 天有提交", sum(1 for r in rows if r["age"] <= 30)),
        ("30–180 天", sum(1 for r in rows if 30 < r["age"] <= 180)),
        ("半年以上", sum(1 for r in rows if r["age"] > 180)),
    ]
    high_star = sum(1 for r in rows if (r.get("stars") or 0) >= HIGH_STAR)
    hist_ref_count = sum(1 for r in rows if r["hist_ref"])

    # 快照积累状态：历史不足时 growth_state=accumulating，不伪造增速数字。
    if snaps:
        first_d = datetime.fromisoformat(snaps[0]["date"]).date()
        last_d = datetime.fromisoformat(snaps[-1]["date"]).date()
        accumulated = (last_d - first_d).days
        growth = {
            "snapshots": len(snaps),
            "first": snaps[0]["date"],
            "latest": snaps[-1]["date"],
            "accumulated_days": accumulated,
            "state": "ready" if len(snaps) >= 2 and accumulated >= 7 else "accumulating",
            "need_d1": max(0, 1 - accumulated),
            "need_d7": max(0, 7 - accumulated),
            "need_d30": max(0, 30 - accumulated),
        }
    else:
        growth = {"snapshots": 0, "first": "", "latest": "", "accumulated_days": 0,
                  "state": "accumulating", "need_d1": 1, "need_d7": 7, "need_d30": 30}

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
        by_id=by_id,
        types=TYPES,
        subs=SUBS,
        sub_icon=SUB_ICON,
        type_counts=type_counts,
        sub_counts=sub_counts,
        submap={t: [{'s': x, 'n': sub_counts[t][x]} for x in SUBS[t]] for t in TYPES},
        scenes=SCENES,
        scene_desc=SCENE_DESC,
        scene_counts=scene_counts,
        membership_total=membership_total,
        membership_subs=membership_subs,
        membership_scenes=membership_scenes,
        multi_count=multi_count,
        en={"type": EN_TYPE, "sub": EN_SUB, "scene": EN_SCENE, "host": EN_HOST, "doclang": EN_DOCLANG},
        fresh_count=fresh_count,
        high_star=high_star,
        high_star_line=HIGH_STAR // 1000,
        trend_count=len(trend_ids),
        ranks=ranks,
        has_history=bool(snaps),
        history_days=len(snaps),
        history_from=snaps[0]["date"] if snaps else "",
        growth=growth,
        hist_ref_count=hist_ref_count,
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
    cohort = cohort_metrics(rows)
    for r in rows:
        mine = {(x["type"], x["sub"]) for x in r["subs"]}
        alt_ids = {a["id"] for a in r["alts"]}
        scored = []
        for x in rows:
            if x["id"] == r["id"] or x["id"] in alt_ids:
                continue
            shared = len(mine & {(y["type"], y["sub"]) for y in x["subs"]})
            same_type = len(set(r["types"]) & set(x["types"]))
            if shared or same_type:
                scored.append((shared, same_type, x.get("metric_value") or 0, x))
        scored.sort(key=lambda t: (-t[0], -t[1], -t[2]))
        related = [t[3] for t in scored[:3]]
        write(
            f"entry/{r['id']}/index.html",
            tpl.render(**common, nav="index", page_path=f"/entry/{r['id']}/", e=r, related=related, co=cohort[r["id"]]),
        )

    lic_counts: dict[str, int] = {}
    for r in rows:
        lic_counts[r["lic_norm"]] = lic_counts.get(r["lic_norm"], 0) + 1
    top = sorted(rows, key=lambda r: -(r.get("metric_value") or 0))[:12]

    tpl = env.get_template("stats.html")
    write(
        "stats/index.html",
        tpl.render(
            **common, nav="stats", page_path="/stats/",
            total_stars=sum(r.get("stars") or 0 for r in rows),
            fresh=sum(1 for r in rows if r["age"] <= 30),
            type_bars=bars([(t, type_counts[t]) for t in TYPES if type_counts[t]], cat="type"),
            scene_bars=bars([(sc, scene_counts[sc]) for sc in SCENES if scene_counts[sc]], cat="scene"),
            activity_bars=bars(activity, color_map={"近 30 天有提交": "#b8f45f", "30–180 天": "#5ee7ff", "半年以上": "#ffc857"}),
            license_bars=bars([(k, v) for k, v in sorted(lic_counts.items(), key=lambda kv: -kv[1])[:8]], cat="license"),
            top_bars=bars([(r["name"], r["stars"] or 0) for r in top]),
        ),
    )

    tpl = env.get_template("404.html")
    write("404.html", tpl.render(**common, nav="index", page_path="/404.html"))

    tpl = env.get_template("about.html")
    write("about/index.html", tpl.render(**common, nav="about", page_path="/about/"))

    api = [{k: v for k, v in r.items() if k not in {"search"}} for r in rows]
    (DIST / "data").mkdir(exist_ok=True)

    def compact(obj) -> str:
        return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))

    (DIST / "data" / "entries.json").write_text(
        compact({"version": APP_VERSION, "generated_at": generated, "count": total,
                  "growth": growth, "entries": api}),
        encoding="utf-8",
    )

    LITE_FIELDS = ["id", "name", "zh", "repo", "type", "sub", "types", "subs",
                   "scene", "scenes", "tags", "summary", "notes", "alt", "updated",
                   "stars", "fresh", "trend", "hist_ref", "lic_norm", "doclang", "host"]
    lite = [{k: r.get(k) for k in LITE_FIELDS} for r in rows]
    (DIST / "data" / "entries-lite.json").write_text(
        compact({"version": APP_VERSION, "generated_at": generated, "count": total,
                 "entries": lite}),
        encoding="utf-8",
    )

    # RSS 2.0：按最后更新时间取最近 FEED_N 条；pubDate 只用真实 updated，不虚构。
    feed_rows = sorted(rows, key=lambda r: r.get("updated") or "", reverse=True)[:FEED_N]
    feed_items = []
    for r in feed_rows:
        title = xml_escape(r.get("zh") or r["name"])
        link = f"{SITE_URL}{BASE}/entry/{r['id']}/"
        desc = xml_escape(r.get("summary") or "")
        pub = ""
        if r.get("updated"):
            try:
                stamp = datetime.fromisoformat(r["updated"]).timestamp()
                pub = f"<pubDate>{formatdate(stamp, usegmt=True)}</pubDate>"
            except ValueError:
                pub = ""
        feed_items.append(
            f"<item><title>{title}</title><link>{link}</link><guid>{link}</guid>"
            f"{pub}<description>{desc}</description></item>"
        )
    feed = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss version="2.0"><channel>',
        "<title>awesome-ai 最新收录</title>",
        f"<link>{SITE_URL}{BASE}/</link>",
        "<description>AI 工具、框架、模型与清单索引的最新更新。</description>",
        f"<lastBuildDate>{formatdate(datetime.fromisoformat(generated).timestamp(), usegmt=True)}</lastBuildDate>",
        *feed_items,
        "</channel></rss>",
    ]
    (DIST / "feed.xml").write_text("\n".join(feed), encoding="utf-8")

    urls = ["/", "/stats/", "/about/", "/feed.xml"] + [f"/entry/{r['id']}/" for r in rows]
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
