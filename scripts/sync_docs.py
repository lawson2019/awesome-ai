#!/usr/bin/env python3
"""把 README / about 里手写的派生计数同步为 data/ 的真实值。

每天新增条目后跑一次即可，不用手动数、也不会漏改某处：

    python3 scripts/sync_docs.py          # 直接改写
    python3 scripts/sync_docs.py --check  # 只检查，有差异时退出码 1

同步内容：
- README：条目总数、类型 / 二级 / 场景个数、类型表标题、场景表各行归属数
- about 页：中英文条目数、类型 / 二级 / 场景个数（共 7 处）

版本号（scripts/build.py 的 APP_VERSION）与 CHANGELOG 不在此脚本范围内，仍需人工更新。
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from taxonomy import SCENES, SUBS, TYPES, normalize  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def collect() -> tuple[int, int, int, int, Counter]:
    type_hits: Counter = Counter()
    sub_hits: Counter = Counter()
    scene_hits: Counter = Counter()
    total = 0
    for path in sorted(DATA.glob("*.json")):
        if path.name in {"meta.json", "history.json"}:
            continue
        for item in json.loads(path.read_text(encoding="utf-8")):
            total += 1
            etype, sub = normalize(item)
            scene = item.get("scene") or "工作与生活"
            also = item.get("also") or {}

            types = {etype, *(also.get("types") or [])}
            subs = {(etype, sub)}
            for pair in also.get("subs") or []:
                subs.add(tuple(pair))
            scenes = {scene, *(also.get("scenes") or [])}

            for t in types:
                type_hits[t] += 1
            for pair in subs:
                sub_hits[pair] += 1
            for s in scenes:
                scene_hits[s] += 1
    return total, len(TYPES), sum(len(v) for v in SUBS.values()), len(SCENES), scene_hits


class Syncer:
    def __init__(self, label: str, text: str):
        self.label = label
        self.text = text
        self.changed = 0
        self.applied = 0
        self.problems: list[str] = []

    def sub(self, pattern: str, repl, expect: int = 1, flags: int = 0) -> None:
        new, n = re.subn(pattern, repl, self.text, flags=flags)
        self.text = new
        self.applied += n
        self.changed += n
        if n < expect:
            self.problems.append(f"{self.label}: pattern `{pattern}` matched {n} < {expect}")


def sync_readme(text: str, total: int, nt: int, ns: int, nsc: int, scene_hits: Counter) -> Syncer:
    s = Syncer("README.md", text)
    s.sub(r"^- \*\*收录 \d+ 条\*\*", lambda m: f"- **收录 {total} 条**", flags=re.M)
    s.sub(r"^- \*\*\d+ 个类型 / \d+ 个二级分类 / \d+ 个使用场景\*\*",
          lambda m: f"- **{nt} 个类型 / {ns} 个二级分类 / {nsc} 个使用场景**", flags=re.M)
    s.sub(r"当前 \*\*\d+ 条\*\*。一条记录对应", lambda m: f"当前 **{total} 条**。一条记录对应")
    s.sub(r"^## 类型与二级分类（\d+ / \d+）", lambda m: f"## 类型与二级分类（{nt} / {ns}）", flags=re.M)

    lines = s.text.split("\n")
    row_re = re.compile(r"^(\| \[([^\]]+)\]\([^)]*\?scene=[^)]+\) \| [^|]+ \| )(\d+)( \|)$")
    matched = 0
    for i, line in enumerate(lines):
        m = row_re.match(line)
        if m and m.group(2) in SCENES:
            new_line = f"{m.group(1)}{scene_hits.get(m.group(2), 0)}{m.group(4)}"
            if new_line != line:
                s.changed += 1
            lines[i] = new_line
            matched += 1
    s.applied += matched
    s.text = "\n".join(lines)
    if matched != len(SCENES):
        s.problems.append(f"README.md: scene table rows matched {matched} != {len(SCENES)}")
    return s


def sync_about(text: str, total: int, nt: int, ns: int, nsc: int) -> Syncer:
    s = Syncer("site/templates/about.html", text)
    s.sub(r"the [\d,]+ summaries and pitfalls", lambda m: f"the {total:,} summaries and pitfalls")
    s.sub(r"当前收录 <b>\d+ 条</b>", lambda m: f"当前收录 <b>{total} 条</b>")
    s.sub(r"selection index of [\d,]+ open-source projects",
          lambda m: f"selection index of {total:,} open-source projects")
    s.sub(r"（当前 \d+）", lambda m: f"（当前 {total}）")
    s.sub(r"共 <b>\d+ 个二级</b>", lambda m: f"共 <b>{ns} 个二级</b>")
    s.sub(r"\d+ types, \d+ subcategories, \d+ usage scenes",
          lambda m: f"{nt} types, {ns} subcategories, {nsc} usage scenes")
    s.sub(r"的定位、\d+ 个类型、\d+ 个二级分类、\d+ 个使用场景",
          lambda m: f"的定位、{nt} 个类型、{ns} 个二级分类、{nsc} 个使用场景")
    s.sub(r"权重模型。\d+ 个类型：", lambda m: f"权重模型。{nt} 个类型：")
    return s


def main() -> int:
    check = "--check" in sys.argv
    total, nt, ns, nsc, scene_hits = collect()
    targets = [
        (ROOT / "README.md", sync_readme),
        (ROOT / "site/templates/about.html", sync_about),
    ]
    dirty = 0
    problems: list[str] = []
    for path, fn in targets:
        before = path.read_text(encoding="utf-8")
        synced = fn(before, total, nt, ns, nsc, scene_hits) if fn is sync_readme else fn(before, total, nt, ns, nsc)
        problems.extend(synced.problems)
        if synced.text != before:
            dirty += 1
            if check:
                print(f"DIFF {path.relative_to(ROOT)}")
            else:
                path.write_text(synced.text, encoding="utf-8")
                print(f"updated {path.relative_to(ROOT)} ({synced.applied} fields)")
        else:
            print(f"ok {path.relative_to(ROOT)}")
    for p in problems:
        print(f"WARN {p}", file=sys.stderr)
    print(f"data: entries={total} types={nt} subs={ns} scenes={nsc}")
    if check:
        return 1 if dirty or problems else 0
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())