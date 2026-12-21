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
APP_VERSION = "0.17.16"
FEED_N = 30
API_SCHEMA_VERSION = 1

# 面向外部 Agent 的静态检索接口使用稳定 ASCII slug，不直接暴露中文路径。
TYPE_SLUGS = {
    "模型": "models",
    "Agent": "agents",
    "工具与协议": "tools",
    "检索与知识": "rag",
    "推理与训练": "inference",
    "评测与观测": "eval",
    "生成媒体": "media",
    "清单": "lists",
}

SUB_SLUGS = {
    ("模型", "LLM"): "llm",
    ("模型", "多模态模型"): "multimodal",
    ("模型", "语音识别"): "speech-recognition",
    ("模型", "嵌入与重排"): "embedding-rerank",
    ("模型", "端侧小模型"): "on-device-models",
    ("Agent", "编排架构"): "orchestration",
    ("Agent", "Agent Harness"): "agent-harness",
    ("Agent", "ADE / 工作台"): "ade-workbench",
    ("Agent", "多智能体"): "multi-agent",
    ("Agent", "个人助理"): "personal-assistant",
    ("Agent", "编码与开发 Agent"): "coding-agent",
    ("Agent", "移动端 Agent"): "mobile-agent",
    ("Agent", "垂直与办公 Agent"): "vertical-office",
    ("Agent", "记忆"): "memory",
    ("工具与协议", "MCP 服务"): "mcp-servers",
    ("工具与协议", "MCP 开发与生态"): "mcp-dev",
    ("工具与协议", "Skill"): "skills",
    ("工具与协议", "交互协议"): "interaction-protocols",
    ("工具与协议", "爬虫与采集"): "crawling",
    ("工具与协议", "浏览器操作"): "browser-automation",
    ("工具与协议", "电脑操作"): "computer-use",
    ("检索与知识", "RAG 框架"): "rag-frameworks",
    ("检索与知识", "文档解析"): "doc-parsing",
    ("检索与知识", "向量库"): "vector-db",
    ("检索与知识", "GraphRAG"): "graphrag",
    ("推理与训练", "推理引擎"): "inference-engines",
    ("推理与训练", "推理服务与部署"): "serving-deploy",
    ("推理与训练", "API 网关与路由"): "api-gateway",
    ("推理与训练", "端侧推理"): "on-device-inference",
    ("推理与训练", "微调与对齐"): "fine-tuning",
    ("推理与训练", "分布式与数据"): "distributed-data",
    ("评测与观测", "评测基准"): "benchmarks",
    ("评测与观测", "评测框架"): "eval-frameworks",
    ("评测与观测", "安全与红队"): "security-red-team",
    ("评测与观测", "可观测与追踪"): "observability",
    ("生成媒体", "图像生成"): "image",
    ("生成媒体", "视频生成"): "video",
    ("生成媒体", "代码生成视频"): "code-to-video",
    ("生成媒体", "语音音频"): "speech-audio",
    ("生成媒体", "3D 与数字人"): "3d-avatars",
    ("清单", "综合清单"): "general-lists",
    ("清单", "垂直清单"): "niche-lists",
    ("清单", "中文与路线"): "chinese-roadmaps",
}

SCENE_SLUGS = {
    "编程开发": "coding",
    "工作与生活": "work-life",
    "研究与分析": "research",
    "内容创作": "content",
    "学习与教学": "learning",
    "数据与自动化": "data-automation",
    "模型与部署": "model-deploy",
}

FIELD_NOTES = {
    "id": "稳定条目标识，用于 /api/entries/{id}.json 与详情页 URL",
    "name": "项目名称",
    "zh": "中文名或中文定位",
    "repo": "GitHub owner/repo，或 Hugging Face repo id",
    "type": "主类型",
    "sub": "主二级分类",
    "scene": "主使用场景",
    "types": "全部类型归属（主类型在首位，可能多归属）",
    "subs": "全部二级归属，[{type, sub}]，主二级在首位",
    "scenes": "全部场景归属（主场景在首位）",
    "tags": "人工标签数组",
    "summary": "中文项目介绍（150–250 字，客观说明定位、核心能力与使用场景）",
    "host": "可自托管程度：yes / partial / no",
    "doclang": "文档语言：英文 / 中文 / 双语",
    "source": "github 或 hf",
    "stars": "GitHub star 快照；HF 条目为 null",
    "likes": "Hugging Face likes 快照；GitHub 条目为 null",
    "downloads": "Hugging Face downloads 快照；GitHub 条目为 null",
    "updated": "最后提交或权重更新日期 YYYY-MM-DD",
    "license": "原始许可标识（接口原样保留）",
    "lic_norm": "归一后的许可简称",
    "lic_cat": "许可选型分类：permissive / copyleft / nc / unknown",
    "fresh": "最后更新距今不超过 30 天",
    "hist_ref": "超过一年未更新或已归档，仅作历史参考",
    "alt": "同类替代项目 repo 列表（库内已有条目）",
}

SEARCH_INDEX_FIELDS = [
    "id", "name", "zh", "repo", "type", "sub", "scene", "types", "scenes",
    "tags", "summary", "source", "stars", "likes", "downloads",
    "updated", "lic_norm", "lic_cat", "host", "doclang", "fresh", "hist_ref",
]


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
            row["search"] = " ".join(
                [row["name"], row.get("zh", ""), row.get("summary", ""),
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


def build_agent_api(api, lite, rows, type_counts, sub_counts, scene_counts, generated, repo, compact) -> dict:
    """生成面向外部 Agent 的只读静态检索接口（/api/* 与 /llms.txt）。

    设计目标：外部 Agent 用 1–3 次小请求完成「按分类找 / 关键词找 / 看详情」，
    不需要整站 HTML，也不默认把 2 MB+ 的全量 entries.json 塞进上下文。
    """
    base_url = f"{SITE_URL}{BASE}"
    total = len(api)

    def url(path: str) -> str:
        return f"{base_url}/{path.lstrip('/')}"

    def need_slug(mapping, key, label):
        slug = mapping.get(key)
        if not slug:
            raise SystemExit(f"missing API slug for {label}: {key!r}")
        return slug

    for label, mapping in (("type", TYPE_SLUGS), ("sub", SUB_SLUGS), ("scene", SCENE_SLUGS)):
        values = list(mapping.values())
        if len(set(values)) != len(values):
            raise SystemExit(f"duplicate API {label} slugs")

    if set(TYPE_SLUGS) != set(TYPES):
        raise SystemExit("TYPE_SLUGS must cover exactly scripts/taxonomy.TYPES")
    expected_subs = {(t, s) for t in TYPES for s in SUBS[t]}
    if set(SUB_SLUGS) != expected_subs:
        raise SystemExit("SUB_SLUGS must cover exactly scripts/taxonomy.SUBS")
    if set(SCENE_SLUGS) != set(SCENES):
        raise SystemExit("SCENE_SLUGS must cover exactly scripts/taxonomy.SCENES")

    api_dir = DIST / "api"
    entries_dir = api_dir / "entries"
    entries_dir.mkdir(parents=True, exist_ok=True)

    for entry in api:
        eid = entry["id"]
        if not eid or "/" in eid or "\\" in eid or eid in {".", ".."}:
            raise SystemExit(f"unsafe entry id for API: {eid!r}")
        (entries_dir / f"{eid}.json").write_text(
            compact({"version": APP_VERSION, "generated_at": generated, "entry": entry}),
            encoding="utf-8",
        )

    row_by_id = {r["id"]: r for r in rows}
    search_entries = []
    for e in lite:
        r = row_by_id[e["id"]]
        search_entries.append({
            "id": e["id"],
            "name": e["name"],
            "zh": e.get("zh", ""),
            "repo": e["repo"],
            "type": e["type"],
            "sub": e["sub"],
            "scene": e["scene"],
            "types": e["types"],
            "scenes": e["scenes"],
            "tags": e.get("tags", []),
            "summary": e.get("summary", ""),
            "source": r["source"],
            "stars": r.get("stars"),
            "likes": r.get("likes"),
            "downloads": r.get("downloads"),
            "updated": r.get("updated"),
            "lic_norm": r.get("lic_norm"),
            "lic_cat": r.get("lic_cat"),
            "host": r.get("host"),
            "doclang": r.get("doclang"),
            "fresh": r.get("fresh"),
            "hist_ref": r.get("hist_ref"),
        })
    (api_dir / "search-index.json").write_text(
        compact({
            "version": APP_VERSION,
            "generated_at": generated,
            "count": total,
            "fields": SEARCH_INDEX_FIELDS,
            "sort": "default order: GitHub stars / Hugging Face likes descending",
            "entries": search_entries,
        }),
        encoding="utf-8",
    )

    type_items = []
    for t in TYPES:
        t_slug = need_slug(TYPE_SLUGS, t, "type")
        t_entries = [e for e in lite if t in e["types"]]
        if len(t_entries) != type_counts[t]:
            raise SystemExit(f"API type count mismatch for {t}: {len(t_entries)} != {type_counts[t]}")
        (api_dir / "by-type").mkdir(parents=True, exist_ok=True)
        (api_dir / "by-type" / f"{t_slug}.json").write_text(
            compact({
                "version": APP_VERSION,
                "generated_at": generated,
                "count": len(t_entries),
                "filter": {"type": {"name": t, "slug": t_slug, "en": EN_TYPE[t]}},
                "entries": t_entries,
            }),
            encoding="utf-8",
        )

        subs_info = []
        for s in SUBS[t]:
            s_slug = need_slug(SUB_SLUGS, (t, s), "sub")
            s_entries = [
                e for e in lite
                if any(x["type"] == t and x["sub"] == s for x in e["subs"])
            ]
            if len(s_entries) != sub_counts[t][s]:
                raise SystemExit(f"API sub count mismatch for {t}/{s}: {len(s_entries)} != {sub_counts[t][s]}")
            sub_dir = api_dir / "by-sub" / t_slug
            sub_dir.mkdir(parents=True, exist_ok=True)
            (sub_dir / f"{s_slug}.json").write_text(
                compact({
                    "version": APP_VERSION,
                    "generated_at": generated,
                    "count": len(s_entries),
                    "filter": {
                        "type": {"name": t, "slug": t_slug, "en": EN_TYPE[t]},
                        "sub": {"name": s, "slug": s_slug, "en": EN_SUB[t][s]},
                    },
                    "entries": s_entries,
                }),
                encoding="utf-8",
            )
            subs_info.append({
                "name": s,
                "slug": s_slug,
                "en": EN_SUB[t][s],
                "count": len(s_entries),
                "endpoint": url(f"api/by-sub/{t_slug}/{s_slug}.json"),
            })

        type_items.append({
            "name": t,
            "slug": t_slug,
            "en": EN_TYPE[t],
            "count": type_counts[t],
            "endpoint": url(f"api/by-type/{t_slug}.json"),
            "subs": subs_info,
        })

    scene_items = []
    for s in SCENES:
        s_slug = need_slug(SCENE_SLUGS, s, "scene")
        s_entries = [e for e in lite if s in e["scenes"]]
        if len(s_entries) != scene_counts[s]:
            raise SystemExit(f"API scene count mismatch for {s}: {len(s_entries)} != {scene_counts[s]}")
        (api_dir / "by-scene").mkdir(parents=True, exist_ok=True)
        (api_dir / "by-scene" / f"{s_slug}.json").write_text(
            compact({
                "version": APP_VERSION,
                "generated_at": generated,
                "count": len(s_entries),
                "filter": {"scene": {"name": s, "slug": s_slug, "en": EN_SCENE[s]}},
                "entries": s_entries,
            }),
            encoding="utf-8",
        )
        scene_items.append({
            "name": s,
            "slug": s_slug,
            "en": EN_SCENE[s],
            "count": scene_counts[s],
            "description": SCENE_DESC[s],
            "endpoint": url(f"api/by-scene/{s_slug}.json"),
        })

    endpoints = {
        "llms_txt": url("llms.txt"),
        "catalog": url("api/index.json"),
        "search_index": url("api/search-index.json"),
        "entry": url("api/entries/{id}.json"),
        "by_type": url("api/by-type/{type_slug}.json"),
        "by_sub": url("api/by-sub/{type_slug}/{sub_slug}.json"),
        "by_scene": url("api/by-scene/{scene_slug}.json"),
        "entries_full": url("data/entries.json"),
        "entries_lite": url("data/entries-lite.json"),
    }
    sub_total = sum(len(v) for v in SUBS.values())
    api_index = {
        "name": "awesome-ai",
        "description": "中文优先的 AI 开源选型索引：每条带 150–250 字中文项目介绍与每日指标快照。",
        "schema_version": API_SCHEMA_VERSION,
        "version": APP_VERSION,
        "generated_at": generated,
        "count": total,
        "site_url": f"{base_url}/",
        "repo_url": f"https://github.com/{repo}",
        "data_license": "CC0-1.0",
        "cors": "*",
        "auth": "none",
        "endpoints": endpoints,
        "recommended_flow": [
            "1. Read this catalog or /llms.txt once.",
            "2. Browse by category with /api/by-type|by-sub|by-scene shards, OR fetch /api/search-index.json once and filter locally for keyword queries.",
            "3. Fetch /api/entries/{id}.json only for shortlisted candidates; avoid loading data/entries.json into context unless doing bulk offline analysis.",
        ],
        "search_index": {
            "endpoint": endpoints["search_index"],
            "count": total,
            "fields": SEARCH_INDEX_FIELDS,
            "sort": "GitHub stars / Hugging Face likes descending (default order)",
            "note": "No server-side ?q= parameter: download once and filter locally. This index carries the full 150–250 character summary plus tags for recall; fetch /api/entries/{id}.json for license, metrics and links.",
        },
        "field_notes": FIELD_NOTES,
        "type_count": len(TYPES),
        "sub_count": sub_total,
        "scene_count": len(SCENES),
        "membership_note": "types/subs/scenes may have multiple memberships; shard counts count memberships, while count is the number of deduplicated entries.",
        "types": type_items,
        "scenes": scene_items,
        "update_policy": "收录每日 09:00（Asia/Shanghai）更新；指标为每日抓取快照，不是实时值。",
        "caveats": [
            "指标是抓取快照，不应作为实时 star / likes / downloads 数据源。",
            "lic_norm 只是归一简称，选型前仍需核对原文许可；lic_cat 是粗分类，不构成法律意见。",
            "summary 是 150–250 字中文项目介绍，说明定位、核心能力与使用场景；许可与平台信息以 license / host / doclang 字段为准。",
            "GitHub Pages CDN 缓存约 10 分钟，偶发 503 可重试 2–3 次。",
        ],
    }
    (api_dir / "index.json").write_text(compact(api_index), encoding="utf-8")

    lines = [
        "# awesome-ai",
        "",
        f"> 中文优先的 AI 开源选型索引：每条带 150–250 字中文项目介绍。当前 {total} 条 / "
        f"{len(TYPES)} 类型 / {sub_total} 二级 / {len(SCENES)} 场景；版本 v{APP_VERSION}，数据日期 {generated}。",
        "",
        f"站点：{base_url}/ · 仓库：https://github.com/{repo} · 数据许可：CC0-1.0",
        "",
        "本文件给外部 Agent / LLM 使用。所有接口都是 GitHub Pages 上的静态 JSON，带 "
        "`Access-Control-Allow-Origin: *`，无需 API Key；中文内容保留原文。",
        "",
        "## 推荐检索流程",
        "",
        f"1. 先读机器目录 [{endpoints['catalog']}]({endpoints['catalog']})（很小）：包含全部分类 slug、计数、字段说明、端点模板。",
        "2. 按分类或场景浏览：直接拉对应分片，例如 "
        "`api/by-type/{type_slug}.json`、`api/by-sub/{type_slug}/{sub_slug}.json`、`api/by-scene/{scene_slug}.json`。",
        f"3. 自由关键词检索：拉一次 [{endpoints['search_index']}]({endpoints['search_index']})（精简索引，含 name / zh / repo / tags / summary / 指标），在本地匹配并过滤；不要为单次查询拉全量 entries.json。",
        "4. 对 3–8 条候选调用 `api/entries/{id}.json` 取完整字段（summary / license / 指标 / 链接），再给出推荐或引用。",
        "5. 仅做整库离线分析时才拉 `data/entries-lite.json` 或 `data/entries.json`。",
        "",
        "## 端点",
        "",
        "| 用途 | URL | 说明 |",
        "| --- | --- | --- |",
        f"| 机器目录 | {endpoints['catalog']} | 分类 slug、计数、字段说明、端点模板 |",
        f"| 轻量搜索索引 | {endpoints['search_index']} | 全量条目，供一次下载后本地过滤 |",
        "| 单条详情 | `api/entries/{id}.json` | 完整项目介绍、许可、指标、链接 |",
        "| 类型分片 | `api/by-type/{type_slug}.json` | 该类型全部条目（精简字段） |",
        "| 二级分片 | `api/by-sub/{type_slug}/{sub_slug}.json` | 该二级全部条目（精简字段） |",
        "| 场景分片 | `api/by-scene/{scene_slug}.json` | 该场景全部条目（精简字段） |",
        f"| 全量精简数据 | {endpoints['entries_lite']} | 兼容旧接口 |",
        f"| 全量完整数据 | {endpoints['entries_full']} | 最大，按需使用 |",
        "",
        f"## 分类（{len(TYPES)} 类型 / {sub_total} 二级）",
        "",
    ]
    for t in type_items:
        lines.append(f"### {t['name']} / {t['en']}（{t['count']} 条）")
        lines.append("")
        lines.append(f"- 全部：[{t['endpoint']}]({t['endpoint']})")
        sub_links = " · ".join(f"[{s['name']}]({s['endpoint']}) ({s['count']})" for s in t["subs"])
        lines.append(f"- 二级：{sub_links}")
        lines.append("")
    lines.append(f"## 使用场景（{len(SCENES)}）")
    lines.append("")
    for s in scene_items:
        lines.append(f"- [{s['name']}]({s['endpoint']})（{s['count']} 条）：{s['description']}")
    lines += [
        "",
        "## 字段与口径",
        "",
        "- 完整字段及含义见 `api/index.json` 的 `field_notes`；搜索索引字段见 `search_index.fields`。",
        "- `type/sub/scene` 是主分类，`types/subs/scenes` 是全部归属（含主分类，可多归属）；分片按归属计数，"
        "所以分类计数之和可大于条目总数，`count` 仍是去重条目数。",
        "- `stars`（GitHub）与 `likes/downloads`（Hugging Face）互斥，另一侧为 null；`source` 标明来源。",
        "- `summary` 是 150–250 字中文项目介绍；`lic_cat` 只把许可粗分为 permissive / copyleft / nc / unknown，"
        "选型前仍需读 `license` / 项目原文。",
        "",
        "## 限制",
        "",
        "- 静态接口没有服务端 `?q=` 查询或分页；请下载 `search-index.json` 后本地筛选，或直接拉分类分片。",
        "- 指标为每日快照，不是实时值；`hist_ref=true` 表示超过一年未更新或已归档，仅作历史参考。",
        "- GitHub Pages CDN 缓存约 10 分钟，偶发 503 时重试 2–3 次即可。",
        "- 避免把 `data/entries.json` 直接灌进上下文；优先「catalog → 分片或搜索索引 → 单条详情」。",
        "",
    ]
    (DIST / "llms.txt").write_text("\n".join(lines), encoding="utf-8")
    return api_index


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

    repo = os.environ.get("GITHUB_REPOSITORY", "lawson2019/awesome-ai")
    # 本仓库自身 star：构建期由 CI 用 GITHUB_TOKEN 写 data/repo.json，取不到就不显示数字
    repo_stars = ""
    try:
        _rj = json.loads((DATA / "repo.json").read_text("utf-8"))
        _n = int(_rj.get("stars") or 0)
        if _n > 0:
            repo_stars = f"{_n/1000:.1f}k".replace(".0k", "k") if _n >= 1000 else str(_n)
    except Exception:
        repo_stars = ""
    common = dict(
        repo_stars=repo_stars,
        base=BASE,
        app_version=APP_VERSION,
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
        has_history=bool(snaps),
        history_days=len(snaps),
        history_from=snaps[0]["date"] if snaps else "",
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
                  "entries": api}),
        encoding="utf-8",
    )

    LITE_FIELDS = ["id", "name", "zh", "repo", "type", "sub", "types", "subs",
                   "scene", "scenes", "tags", "summary", "alt", "updated",
                   "stars", "fresh", "hist_ref", "lic_norm", "doclang", "host"]
    lite = [{k: r.get(k) for k in LITE_FIELDS} for r in rows]
    (DIST / "data" / "entries-lite.json").write_text(
        compact({"version": APP_VERSION, "generated_at": generated, "count": total,
                 "entries": lite}),
        encoding="utf-8",
    )

    build_agent_api(
        api=api, lite=lite, rows=rows, type_counts=type_counts,
        sub_counts=sub_counts, scene_counts=scene_counts,
        generated=generated, repo=repo, compact=compact,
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
