#!/usr/bin/env python3
"""Sync mods from anthropics/claude-code-playground into this marketplace.

Usage: sync-upstream.py <upstream-mods-dir> <repo-root>

- Copies every mod folder listed in upstream's marketplace.json (mod code untouched).
- Removes mod folders that upstream no longer lists.
- Rewrites our marketplace.json "plugins" list from upstream, keeping our own
  name / owner / metadata.
- Records the upstream commit in NOTICE.
Prints a short change summary; exit code 0 either way.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

up = Path(sys.argv[1]).resolve()
root = Path(sys.argv[2]).resolve()
up_commit = sys.argv[3] if len(sys.argv) > 3 else ""
up_date = sys.argv[4] if len(sys.argv) > 4 else ""

up_mkt = json.loads((up / ".claude-plugin/marketplace.json").read_text())
our_mkt_path = root / ".claude-plugin/marketplace.json"
our_mkt = json.loads(our_mkt_path.read_text())

up_names = []
for p in up_mkt["plugins"]:
    src = p["source"]
    if not (isinstance(src, str) and src.startswith("./")):
        print(f"skip {p['name']}: non-local source {src!r}")
        continue
    name = src[2:].strip("/")
    if "/" in name or name in ("", ".", ".."):
        print(f"skip {p['name']}: unexpected path {src!r}")
        continue
    up_names.append((p, name))

old_names = {p["source"][2:].strip("/") for p in our_mkt.get("plugins", [])}
new_names = {n for _, n in up_names}

for _, name in up_names:
    dst = root / name
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(up / name, dst)

for name in old_names - new_names:
    d = root / name
    if d.is_dir():
        shutil.rmtree(d)
        print(f"removed {name} (no longer upstream)")
for name in new_names - old_names:
    print(f"added {name}")

our_mkt["plugins"] = [p for p, _ in up_names]
our_mkt_path.write_text(json.dumps(our_mkt, indent=2, ensure_ascii=False) + "\n")

if up_commit:
    notice = root / "NOTICE"
    lines = notice.read_text().splitlines()
    out = []
    for line in lines:
        if line.startswith("(commit "):
            line = f"(commit {up_commit}, {up_date})."
        out.append(line)
    notice.write_text("\n".join(out) + "\n")
