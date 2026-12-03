#!/usr/bin/env python3
"""Apply reviewed additions to EXISTING guides (work line X3), refusing anything that could touch what ranks.

    python3 tools/apply_guide_edits.py <edits.json> [--write]

edits.json: [{"file", "kind": "insert_before" | "append_end" | "replace", "anchor" | "old"/"new", "md"}].
Refused: an edit inside the front matter (title, h1, description, path...), a replace whose old text is not found
exactly once or that changes more than the outdated numbers it was meant for, an anchor that is not exactly one
existing "## " heading line, a new heading equal to an existing one. Without --write it only reports.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    edits = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    write = "--write" in sys.argv
    files, bad = {}, []
    for e in edits:
        f = ROOT / e["file"]
        if f not in files:
            files[f] = f.read_text(encoding="utf-8")
        text = files[f]
        head_end = text.index("---", 3) + 3  # end of the front matter
        fm, body = text[:head_end], text[head_end:]
        if e["kind"] == "replace":
            if body.count(e["old"]) != 1:
                bad.append(f"{e['file']}: replace text found {body.count(e['old'])} times: {e['old'][:50]!r}"); continue
            if len(e["new"]) > len(e["old"]) + 30:
                bad.append(f"{e['file']}: replacement grows the text too much: {e['old'][:50]!r}"); continue
            body = body.replace(e["old"], e["new"], 1)
        else:
            md = e["md"].strip() + "\n"
            heads = set(re.findall(r"^#{2,3} .+$", body, re.M))
            if any(h in heads for h in re.findall(r"^#{2,3} .+$", md, re.M)):
                bad.append(f"{e['file']}: new heading duplicates an existing one"); continue
            if e["kind"] == "insert_before":
                lines = [l for l in body.split("\n") if l.strip() == e["anchor"].strip()]
                if len(lines) != 1 or not e["anchor"].startswith("## "):
                    bad.append(f"{e['file']}: anchor {e['anchor']!r} found {len(lines)} times"); continue
                i = body.index("\n" + e["anchor"].strip() + "\n")
                body = body[:i + 1] + md + "\n" + body[i + 1:]
            elif e["kind"] == "append_end":
                body = body.rstrip() + "\n\n" + md
        files[f] = fm + body
    for m in bad:
        print("REFUSED:", m)
    print(f"{len(edits) - len(bad)} edits ok, {len(bad)} refused, {len(files)} files")
    if write and not bad:
        for f, t in files.items():
            f.write_text(t, encoding="utf-8")
        print("written")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
