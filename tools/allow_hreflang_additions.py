#!/usr/bin/env python3
"""Approve hreflang ADDITIONS on existing pages, and nothing else (owner's decision 2, 2026-12-03).

    python3 tools/allow_hreflang_additions.py [--base origin/main] [--why "..."] [--write]

Run after build.py. For every page that exists at --base and whose hreflang set changed, the change is
approvable only if every old (code, URL) pair is still there, x-default included, and the added pairs point
to pages that exist in the working tree (a real counterpart). Approvable changes are printed and, with --write,
added to tools/guard_allow.json as exact entries (file, field "hreflang", the full new value), so
site_guard.py lets exactly these through and blocks any other hreflang change. Anything not approvable is listed
and exits 1. Delete the entries once the change is live.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import site_guard as G  # noqa: E402

SITE = "https://biblyx.com"


def page_exists(url: str) -> bool:
    rel = url.replace(SITE, "").strip("/")
    return (G.ROOT / rel / "index.html").exists() if rel else (G.ROOT / "index.html").exists()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="origin/main")
    ap.add_argument("--why", default="owner 2026-12-03 decision 2: hreflang additions for real counterparts only")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    old, new = G.base_files(args.base), G.work_files()
    ok, bad = [], []
    for n in sorted(set(old) & set(new)):
        if n in G.WHOLE_FILES or n == "sitemap.xml" or old[n] == new[n]:
            continue
        a, b = G.fields(old[n])["hreflang"], G.fields(new[n])["hreflang"]
        if a == b:
            continue
        pa, pb = {tuple(x) for x in json.loads(a)}, {tuple(x) for x in json.loads(b)}
        added = pb - pa
        if not pa <= pb:
            bad.append(f"{n}: removes or changes {sorted(pa - pb)}")
        elif missing := [u for _, u in added if not page_exists(u)]:
            bad.append(f"{n}: adds links to pages that do not exist: {missing}")
        else:
            ok.append({"file": n, "field": "hreflang", "to": b, "why": f"{args.why}; adds {sorted(c for c, _ in added)}"})
    for e in ok:
        print("approvable:", e["file"], e["why"].split("; ")[-1])
    for m in bad:
        print("NOT approvable:", m)
    if args.write and ok:
        rules = json.loads(G.ALLOW.read_text(encoding="utf-8")) if G.ALLOW.exists() else []
        keep = [r for r in rules if not (r.get("field") == "hreflang" and r.get("file") in {e["file"] for e in ok})]
        G.ALLOW.write_text(json.dumps(keep + ok, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{len(ok)} entries written to {G.ALLOW.relative_to(G.ROOT)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
