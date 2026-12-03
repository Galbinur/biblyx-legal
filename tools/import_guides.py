#!/usr/bin/env python3
"""Write drafted NEW guides into guides/<folder>/<lang>.md after the checks every guide must pass.

    python3 tools/import_guides.py <drafts.json> [--write]

drafts.json: [{"folder", "lang", "md"}]. Refused: an existing file (new guides only), title over 60 characters,
description outside 110–165, a slogan field that is not the exact slogan of build.py, the slogan not exactly once
in the body, "***" (breaks the Markdown renderer), under 700 words without `short: yes`, a path already used.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    src = (ROOT / "build.py").read_text(encoding="utf-8")
    slogan = dict(re.findall(r'"(\w\w)": "([^"]+)"', src[src.index("SLOGAN = "):src.index("# Filled in by main()")]))
    used = set()
    for f in (ROOT / "guides").glob("*/*.md"):
        m = re.search(r"^path:\s*(.+)$", f.read_text(encoding="utf-8"), re.M)
        if m:
            used.add((f.stem, m.group(1).strip()))
    drafts = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    ok, bad = [], []
    for d in drafts:
        p = ROOT / "guides" / d["folder"] / f"{d['lang']}.md"
        md = d["md"].strip() + "\n"
        fm = md.split("---")[1]
        meta = dict(re.findall(r"^(\w+):\s*(.*)$", fm, re.M))
        body = md.split("---", 2)[2]
        why = []
        if p.exists(): why.append("file exists")
        if len(meta.get("title", "")) > 60: why.append(f"title {len(meta['title'])}")
        if not 110 <= len(meta.get("description", "")) <= 165: why.append(f"description {len(meta.get('description', ''))}")
        if meta.get("slogan") != slogan[d["lang"]]: why.append("slogan field")
        if body.count(slogan[d["lang"]]) != 1: why.append(f"slogan {body.count(slogan[d['lang']])}x in body")
        if "***" in body: why.append("***")
        if len(body.split()) < 700 and meta.get("short") != "yes": why.append(f"{len(body.split())} words")
        if (d["lang"], meta.get("path")) in used: why.append("path in use")
        used.add((d["lang"], meta.get("path")))
        (bad if why else ok).append((d, p, md, why))
    for d, p, md, why in bad:
        print("REFUSED", d["folder"], d["lang"], why)
    print(f"{len(ok)} ok, {len(bad)} refused")
    if "--write" in sys.argv:
        for d, p, md, _ in ok:
            p.parent.mkdir(exist_ok=True)
            p.write_text(md, encoding="utf-8")
        print(f"{len(ok)} written")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
