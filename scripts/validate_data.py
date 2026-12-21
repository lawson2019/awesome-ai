#!/usr/bin/env python3
"""校验 data/：条目完整性、多归属规则、taxonomy 合法性、meta 一致性。

用法：
    python3 scripts/validate_data.py            # 校验并打印分布
    python3 scripts/validate_data.py --quiet    # 只报错
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

from taxonomy import HOST_LABEL, SCENES, SUBS, TYPES, normalize

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

MAX_TYPES = 3      # 1 主 + 2 次
MAX_SUBS = 3       # 1 主 + 2 次
MAX_SCENES = 2     # 1 主 + 1 次


def fail(msg: str) -> None:
    print(f"FAIL {msg}", file=sys.stderr)
    raise SystemExit(1)


def main() -> int:
    quiet = "--quiet" in sys.argv
    entries: list[dict] = []
    seen_id: dict[str, str] = {}
    seen_repo: dict[str, str] = {}
    for path in sorted(DATA.glob("*.json")):
        if path.name in {"meta.json", "history.json"}:
            continue
        for item in json.loads(path.read_text(encoding="utf-8")):
            eid = item.get("id") or ""
            if not eid:
                fail(f"{path.name}: entry without id")
            if eid in seen_id:
                fail(f"duplicate id `{eid}` in {path.name} and {seen_id[eid]}")
            seen_id[eid] = path.name
            repo = item.get("repo") or ""
            if not repo:
                fail(f"{eid}: entry without repo")
            if repo in seen_repo:
                fail(f"duplicate repo `{repo}` in {path.name} and {seen_repo[repo]}")
            seen_repo[repo] = path.name
            entries.append({**item, "_file": path.name})

    total = len(entries)
    if total == 0:
        fail("no entries")

    type_hits, sub_hits, scene_hits = Counter(), Counter(), Counter()
    multi = 0
    for e in entries:
        eid = e["id"]
        etype, sub = normalize(e)
        if etype not in TYPES:
            fail(f"{eid}: unknown primary type `{etype}`")
        if sub not in SUBS[etype]:
            fail(f"{eid}: unknown primary sub `{etype}/{sub}`")
        scene = e.get("scene") or "工作与生活"
        if scene not in SCENES:
            fail(f"{eid}: unknown scene `{scene}`")

        also = e.get("also") or {}
        if not isinstance(also, dict):
            fail(f"{eid}: `also` must be an object")
        unknown = set(also) - {"types", "subs", "scenes"}
        if unknown:
            fail(f"{eid}: unknown also keys {sorted(unknown)}")

        types = [etype]
        for t in also.get("types") or []:
            if t not in TYPES:
                fail(f"{eid}: unknown also type `{t}`")
            if t not in types:
                types.append(t)

        subs = [(etype, sub)]
        for pair in also.get("subs") or []:
            if not isinstance(pair, (list, tuple)) or len(pair) != 2:
                fail(f"{eid}: also.subs must be [type, sub]")
            t, s = pair
            if t not in TYPES or s not in SUBS.get(t, []):
                fail(f"{eid}: unknown also sub `{t}/{s}`")
            if (t, s) not in subs:
                subs.append((t, s))

        scenes = [scene]
        for s in also.get("scenes") or []:
            if s not in SCENES:
                fail(f"{eid}: unknown also scene `{s}`")
            if s not in scenes:
                scenes.append(s)

        if len(types) > MAX_TYPES:
            fail(f"{eid}: {len(types)} types (max {MAX_TYPES})")
        if len(subs) > MAX_SUBS:
            fail(f"{eid}: {len(subs)} subs (max {MAX_SUBS})")
        if len(scenes) > MAX_SCENES:
            fail(f"{eid}: {len(scenes)} scenes (max {MAX_SCENES})")
        for t, s in subs:
            if t not in types:
                fail(f"{eid}: sub `{t}/{s}` but type `{t}` not in types")
        if (etype, sub) != subs[0] or etype != types[0] or scene != scenes[0]:
            fail(f"{eid}: primary membership must be first")

        for t in types:
            type_hits[t] += 1
        for pair in subs:
            sub_hits[pair] += 1
        for s in scenes:
            scene_hits[s] += 1
        if len(types) + len(subs) + len(scenes) > 3:
            multi += 1

    meta = json.loads((DATA / "meta.json").read_text(encoding="utf-8"))
    repos = meta["repos"]
    if int(meta.get("count") or -1) != len(repos):
        fail(f"meta count {meta.get('count')} != repos {len(repos)}")
    if int(meta.get("count") or -1) != total:
        fail(f"meta count {meta.get('count')} != entries {total}")
    known = {e["repo"] for e in entries}
    if known != set(repos):
        miss = sorted(known - set(repos))[:5]
        stale = sorted(set(repos) - known)[:5]
        fail(f"meta mismatch: entries={len(known)} meta={len(repos)} missing={miss} stale={stale}")
    for e in entries:
        if e["repo"] not in repos:
            fail(f"{e['id']}: repo `{e['repo']}` missing from meta.repos")
    for e in entries:
        if not e.get("host") or e["host"] not in HOST_LABEL:
            fail(f"{e['id']}: host `{e.get('host')}` not in {list(HOST_LABEL)}")
        if not e.get("doclang"):
            fail(f"{e['id']}: missing doclang")
        if "notes" in e:
            fail(f"{e['id']}: `notes` has been removed; fold factual context into summary")
        summary = e.get("summary") or ""
        if not summary:
            fail(f"{e['id']}: missing summary")
        if not 150 <= len(summary) <= 250:
            fail(f"{e['id']}: summary must be 150–250 chars (got {len(summary)})")

    if quiet:
        print(f"OK {total} entries")
        return 0

    print(f"OK {total} entries, {len(repos)} meta repos")
    print(f"归属总数：类型 {sum(type_hits.values())} / 二级 {sum(sub_hits.values())} / 场景 {sum(scene_hits.values())}")
    print(f"多归属条目：{multi}（{multi / total * 100:.1f}%）")
    print("\n类型归属：")
    for t in TYPES:
        print(f"  {t:<8} {type_hits[t]:>4}")
    print("\n场景归属：")
    for s in SCENES:
        print(f"  {s:<8} {scene_hits[s]:>4}")
    print("\n二级归属（仅非零）：")
    for t in TYPES:
        for s in SUBS[t]:
            if sub_hits[(t, s)]:
                print(f"  {t}/{s:<12} {sub_hits[(t, s)]:>4}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
