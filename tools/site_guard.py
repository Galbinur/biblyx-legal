#!/usr/bin/env python3
"""Compare the site in the working tree with a git ref and stop changes nobody approved.
Standard library only.

    python3 tools/site_guard.py                 compare with origin/main
    python3 tools/site_guard.py --base HEAD~1   compare with another ref
    python3 tools/site_guard.py --report out.md also write the full report

Run it after `python3 build.py` and before every push. It reads the HTML, sitemap.xml,
robots.txt and _redirects of both sides and sorts every difference into:

  BLOCK  a search-relevant field changed on a page that already existed, a page or a
         sitemap URL disappeared, or robots.txt / _redirects changed. Exit code 1,
         unless the exact change is listed in tools/guard_allow.json (see below).
  NOTE   new pages, new sitemap URLs, body text changes (word counts), other markup.

Search-relevant fields: <title>, meta description, canonical, meta robots, <html lang>,
hreflang links, <h1>, og:title, og:description, og:url, and the JSON-LD @type list.

tools/guard_allow.json lists approved changes, one object each:
  {"file": "de/index.html", "field": "title", "to": "<new value>", "why": "owner, 2026-12-.."}
"file" may be "*" (every page) and "to" may be omitted (any new value); keep both as narrow
as possible and delete the entries once the change is live.
"""
import argparse
import html
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALLOW = ROOT / "tools" / "guard_allow.json"
SKIP_DIRS = {"assets", "screens", "tools", "guides", "data", "__pycache__", ".git"}
WHOLE_FILES = ["robots.txt", "_redirects"]

FIELDS = {
    "title": r"<title>(.*?)</title>",
    "description": r'<meta\s+name="description"\s+content="([^"]*)"',
    "canonical": r'<link\s+rel="canonical"\s+href="([^"]+)"',
    "robots": r'<meta\s+name="robots"\s+content="([^"]*)"',
    "lang": r'<html[^>]*\blang="([^"]+)"',
    "h1": r"<h1[^>]*>(.*?)</h1>",
    "og:title": r'<meta\s+property="og:title"\s+content="([^"]*)"',
    "og:description": r'<meta\s+property="og:description"\s+content="([^"]*)"',
    "og:url": r'<meta\s+property="og:url"\s+content="([^"]*)"',
}


def git(*args) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def base_files(ref: str) -> dict:
    names = [n for n in git("ls-tree", "-r", "--name-only", ref).splitlines()
             if (n.endswith(".html") and n.split("/")[0] not in SKIP_DIRS) or n in WHOLE_FILES + ["sitemap.xml"]]
    out = {}
    for n in names:
        out[n] = subprocess.run(["git", "show", f"{ref}:{n}"], cwd=ROOT, capture_output=True).stdout.decode("utf-8", "replace")
    return out


def work_files() -> dict:
    out = {}
    for p in ROOT.rglob("*.html"):
        rel = p.relative_to(ROOT)
        if rel.parts[0] not in SKIP_DIRS:
            out[str(rel)] = p.read_text(encoding="utf-8", errors="replace")
    for n in WHOLE_FILES + ["sitemap.xml"]:
        if (ROOT / n).exists():
            out[n] = (ROOT / n).read_text(encoding="utf-8")
    return out


def fields(t: str) -> dict:
    f = {}
    for k, pat in FIELDS.items():
        m = re.search(pat, t, re.S | re.I)
        v = html.unescape(m.group(1)) if m else None
        if v is not None and k == "h1":
            v = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", v)).strip()
        f[k] = v
    f["hreflang"] = json.dumps(sorted(re.findall(
        r'<link\s+rel="alternate"\s+hreflang="([^"]+)"\s+href="([^"]+)"', t)))
    types = re.findall(r'"@type"\s*:\s*"([^"]+)"', t)
    f["jsonld_types"] = " ".join(sorted(set(types)))
    return f


def words(t: str) -> list:
    t = re.sub(r"<(script|style)\b.*?</\1>", " ", t, flags=re.S | re.I)
    return html.unescape(re.sub(r"<[^>]+>", " ", t)).split()


def allowed(rules, file, field, new) -> bool:
    for r in rules:
        if r.get("field") == field and r.get("file") in (file, "*") and ("to" not in r or r["to"] == new):
            return True
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="origin/main")
    ap.add_argument("--report")
    args = ap.parse_args()
    rules = json.loads(ALLOW.read_text(encoding="utf-8")) if ALLOW.exists() else []
    old, new = base_files(args.base), work_files()
    block, note = [], []

    def flag(kind, msg, file=None, field=None, value=None):
        if kind == "BLOCK" and file and allowed(rules, file, field, value):
            note.append(f"allowed: {msg}")
        else:
            (block if kind == "BLOCK" else note).append(msg)

    for n in sorted(set(old) | set(new)):
        a, b = old.get(n), new.get(n)
        if a == b:
            continue
        if n in WHOLE_FILES:
            flag("BLOCK", f"{n} changed", n, "file", None)
            continue
        if n == "sitemap.xml":
            ua = set(re.findall(r"<loc>([^<]+)</loc>", a or ""))
            ub = set(re.findall(r"<loc>([^<]+)</loc>", b or ""))
            for u in sorted(ua - ub):
                flag("BLOCK", f"sitemap.xml: URL removed {u}", n, "url", u)
            for u in sorted(ub - ua):
                note.append(f"sitemap.xml: URL added {u}")
            continue
        if a is None:
            note.append(f"new page {n}: {fields(b)['title']!r}")
            continue
        if b is None:
            flag("BLOCK", f"page removed: {n}", n, "page", None)
            continue
        fa, fb = fields(a), fields(b)
        for k in fa:
            if fa[k] != fb[k]:
                flag("BLOCK", f"{n}: {k} changed\n    was: {fa[k]}\n    now: {fb[k]}", n, k, fb[k])
        wa, wb = words(a), words(b)
        if wa != wb:
            note.append(f"{n}: visible text changed ({len(wa)} → {len(wb)} words)")
        elif fa == fb:
            note.append(f"{n}: markup changed, same text and fields")

    lines = [f"site_guard: base {args.base}", f"BLOCK: {len(block)}", *block, f"NOTE: {len(note)}", *note]
    if args.report:
        Path(args.report).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:2] + block[:40] + [lines[2 + len(block)]] + note[:40]))
    if len(note) > 40:
        print(f"  … {len(note) - 40} more notes (use --report)")
    return 1 if block else 0


if __name__ == "__main__":
    sys.exit(main())
