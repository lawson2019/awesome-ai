#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path.cwd()
path = ROOT / "data/meta.json"
meta = json.loads(path.read_text(encoding="utf-8"))
fix = {
    "magnitudedev/magnitude": "Apache-2.0",
    "ParadevAI/Paradev": "MIT",
    "ccch1mneyyy/dsh-Go": "AGPL-3.0",
    "MemMachine/MemMachine": "Apache-2.0",
    "NVIDIA/NemoClaw": "Apache-2.0",
    "LumineResearch/Lumine2": "Apache-2.0",
}
repos = meta["repos"]
for repo, lic in fix.items():
    if repo in repos:
        repos[repo]["license"] = lic
        print(repo, "->", lic)
path.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("done")
