#!/usr/bin/env python3
"""Read-along data for the audiobook player on book pages (owner 2026-12-04: listen like on the story pages,
with the sentence being read highlighted).

    python3 tools/read_along.py            write library/read/<lang>/<book id>/chNNN.json for every audiobook chapter

Source: the chapter timing files in R2 (library/books/<id>.json -> audio.chapters[].timing, made by the narration
pipeline). Each output keeps only what the page needs, {"text": "...", "s": [[start, end, t0, t1], ...]}: sentence
character offsets in the text and their start/end second in the chapter MP3. Served from biblyx.com itself, so the
page needs no CORS rule on library.biblyx.com. Rerun after a re-narration; build.py checks the files exist.
"""
import json
import ssl
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def fetch(url):
    ctx = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt") if Path("/root/.ccr/ca-bundle.crt").exists() else None
    req = urllib.request.Request(url, headers={"User-Agent": "biblyx-build"})
    return json.loads(urllib.request.urlopen(req, context=ctx, timeout=60).read().decode("utf-8"))


def main():
    n = 0
    for f in sorted((ROOT / "library" / "books").glob("*.json")):
        b = json.loads(f.read_text(encoding="utf-8"))
        if not b.get("audio"):
            continue
        for c in b["audio"]["chapters"]:
            d = fetch(c["timing"])
            out = {"text": d["text"], "s": [[s["start"], s["end"], round(s["t0"], 2), round(s["t1"], 2)] for s in d["sentences"]]}
            p = ROOT / "library" / "read" / b["lang"] / b["id"] / f"ch{c['n']:03d}.json"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
            n += 1
    print(f"{n} chapter files written")


if __name__ == "__main__":
    sys.exit(main())
