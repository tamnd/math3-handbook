#!/usr/bin/env python3
"""Export the roadmap of Math 3.0 to roadmap.yaml, and check it.

The roadmap is a folder of Markdown shelf files (S-school.md, F-foundations.md, ...). Each volume
in a shelf file is a level-3 heading "### <code> <title>" followed by one fenced YAML block. This
script reads those blocks and writes the catalogue roadmap.yaml at the root of the handbook.

usage:
  uv run --with pyyaml python tools/roadmap_export.py export [ROADMAP_DIR] [-o roadmap.yaml]
  uv run --with pyyaml python tools/roadmap_export.py check  [ROADMAP_DIR] [--yaml roadmap.yaml]

ROADMAP_DIR defaults to docs/plan/roadmap. `check` validates the blocks (fields, levels, unique
codes, prerequisites that exist and respect the level order, no cycles) and, when the file given
by --yaml exists, fails if it differs from what `export` would write.

The full checks of the roadmap (redundant prerequisites, MSC coverage, reading paths, generated
tables) belong to `mhb roadmap check` in tamnd/math3-agent.
"""

import argparse
import glob
import json
import os
import re
import sys

import yaml

LEVELS = ["elementary", "middle", "high", "undergraduate", "graduate", "research"]
RANK = {level: i for i, level in enumerate(LEVELS)}
SHELF_ORDER = "SFANGTDPCX"
SHELF_NAME = {
    "S": "School",
    "F": "Foundations",
    "A": "Algebra",
    "N": "Analysis",
    "G": "Geometry and topology",
    "T": "Number theory",
    "D": "Discrete mathematics",
    "P": "Probability and statistics",
    "C": "Computation and applications",
    "X": "Frontiers",
}
STATUSES = {"planned", "writing", "review", "released", "redirect", "withdrawn"}
REQUIRED = ["code", "title", "slug", "level", "prereqs", "pages", "msc", "status"]
HEAD = re.compile(r"^### ([A-Z]\d+) (.+?)\s*$")
CODE = re.compile(r"^[A-Z]\d+$")
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
HEADER = """\
# The catalogue of the volumes of Math 3.0.
# Generated from the YAML blocks of docs/plan/roadmap/<shelf>.md by tools/roadmap_export.py.
# Do not edit by hand: change the shelf file, then run
#   uv run --with pyyaml python tools/roadmap_export.py export
# docs/roadmap.md explains the fields.
"""


def parse(root):
    """Return ({code: block}, [problems]) for the shelf files in root."""
    vols, errs = {}, []
    paths = sorted(glob.glob(os.path.join(root, "[A-Z]-*.md")))
    if not paths:
        errs.append(f"{root}: no shelf files")
    for path in paths:
        name = os.path.basename(path)
        with open(path, encoding="utf-8") as f:
            lines = f.read().split("\n")
        i = 0
        while i < len(lines):
            m = HEAD.match(lines[i])
            if not m:
                i += 1
                continue
            code, title = m.group(1), m.group(2)
            j = i + 1
            while j < len(lines) and lines[j].strip() == "":
                j += 1
            if j >= len(lines) or lines[j].strip() != "```yaml":
                errs.append(f"{name}:{i + 1}: {code}: no yaml block after the heading")
                i += 1
                continue
            k = j + 1
            while k < len(lines) and lines[k].strip() != "```":
                k += 1
            try:
                d = yaml.safe_load("\n".join(lines[j + 1 : k])) or {}
            except yaml.YAMLError as e:
                errs.append(f"{name}:{j + 1}: {code}: bad yaml: {e}")
                i = k + 1
                continue
            d["_head_code"], d["_head_title"], d["_where"] = code, title, f"{name}:{i + 1}"
            if code in vols:
                errs.append(f"{name}:{i + 1}: code {code} given twice (also {vols[code]['_where']})")
            vols[code] = d
            i = k + 1
    return vols, errs


def check(vols):
    """Return the problems of the blocks."""
    errs = []
    for c, d in vols.items():
        w = f"{d['_where']}: {c}"
        for f in REQUIRED:
            if f not in d:
                errs.append(f"{w}: missing field {f}")
        if d.get("code") != d["_head_code"]:
            errs.append(f"{w}: code field {d.get('code')} differs from the heading")
        if not CODE.match(c) or c[0] not in SHELF_NAME:
            errs.append(f"{w}: bad code")
        if d.get("title") != d["_head_title"]:
            errs.append(f"{w}: title differs from the heading")
        if not SLUG.match(str(d.get("slug", ""))):
            errs.append(f"{w}: bad slug {d.get('slug')!r}")
        if d.get("status") not in STATUSES:
            errs.append(f"{w}: unknown status {d.get('status')}")
        if not isinstance(d.get("pages"), int) or d["pages"] <= 0:
            errs.append(f"{w}: pages must be a positive integer")
        lv = d.get("level")
        if lv not in RANK:
            errs.append(f"{w}: unknown level {lv}")
            continue
        if lv == "undergraduate" and d.get("year") not in (1, 2, 3, 4):
            errs.append(f"{w}: undergraduate volume without year 1 to 4")
        if lv != "undergraduate" and d.get("year") is not None:
            errs.append(f"{w}: year on a {lv} volume")
        if lv in ("elementary", "middle", "high") and c[0] == "S" and not d.get("grades"):
            errs.append(f"{w}: school volume without grades")
        for p in d.get("prereqs") or []:
            if p not in vols:
                errs.append(f"{w}: unknown prerequisite {p}")
                continue
            q = vols[p]
            ql = q.get("level")
            if ql not in RANK:
                continue
            if RANK[ql] > RANK[lv]:
                errs.append(f"{w}: prerequisite {p} has a higher level ({ql} > {lv})")
            elif ql == lv == "undergraduate" and (q.get("year") or 0) > (d.get("year") or 0):
                errs.append(f"{w}: prerequisite {p} has a later year ({q.get('year')} > {d.get('year')})")
    # cycles, by depth-first search
    color = {}

    def visit(c, stack):
        color[c] = 1
        for p in vols[c].get("prereqs") or []:
            if p not in vols:
                continue
            if color.get(p) == 1:
                errs.append("cycle: " + " -> ".join(stack + [c, p]))
            elif not color.get(p):
                visit(p, stack + [c])
        color[c] = 2

    for c in sorted(vols, key=order_key):
        if not color.get(c):
            visit(c, [])
    return errs


def order_key(c):
    return (SHELF_ORDER.index(c[0]) if c[0] in SHELF_ORDER else 99, int(c[1:]) if c[1:].isdigit() else 0)


def scalar(v):
    """Write one scalar as YAML: plain when that is safe, else double-quoted (JSON is valid YAML)."""
    if isinstance(v, bool) or v is None:
        raise ValueError(f"unexpected value {v!r}")
    if isinstance(v, int):
        return str(v)
    s = str(v)
    plain = re.fullmatch(r"[A-Za-z][A-Za-z0-9 ,.'()+/-]*", s) and not s.endswith(" ")
    if plain and yaml.safe_load(s) == s:
        return s
    return json.dumps(s, ensure_ascii=False)


def flow(values):
    return "[" + ", ".join(scalar(v) for v in values) + "]"


def render(vols):
    out = [HEADER]
    out.append("shelves:")
    for s in SHELF_ORDER:
        out.append(f"  {s}: {scalar(SHELF_NAME[s])}")
    out.append("")
    out.append("levels: " + flow(LEVELS))
    out.append("")
    out.append("volumes:")
    for c in sorted(vols, key=order_key):
        d = vols[c]
        out.append(f"  - code: {c}")
        out.append(f"    title: {scalar(d['title'])}")
        out.append(f"    slug: {d['slug']}")
        out.append(f"    shelf: {c[0]}")
        out.append(f"    level: {d['level']}")
        if d.get("year") is not None:
            out.append(f"    year: {d['year']}")
        if d.get("grades"):
            out.append(f"    grades: {flow(d['grades'])}")
        out.append(f"    budget: {d['pages']}")
        out.append(f"    prerequisites: {flow(d.get('prereqs') or [])}")
        out.append(f"    msc: {flow(d.get('msc') or [])}")
        out.append(f"    status: {d['status']}")
        if d.get("state"):
            out.append(f"    state: {scalar(str(d['state']))}")
    text = "\n".join(out) + "\n"
    verify(vols, text)
    return text


def verify(vols, text):
    """Load the rendered text back and compare it with the blocks, so the writer cannot drift."""
    data = yaml.safe_load(text)
    got = {v["code"]: v for v in data["volumes"]}
    assert list(got) == sorted(vols, key=order_key)
    for c, d in vols.items():
        v = got[c]
        assert v["title"] == d["title"] and v["slug"] == d["slug"] and v["level"] == d["level"], c
        assert v["budget"] == d["pages"] and v["prerequisites"] == (d.get("prereqs") or []), c
        assert [str(x) for x in v["msc"]] == [str(x) for x in d.get("msc") or []], c
        assert v.get("year") == d.get("year") and v.get("grades") == (d.get("grades") or None), c


def summary(vols):
    edges = sum(len(d.get("prereqs") or []) for d in vols.values())
    pages = sum(d.get("pages") or 0 for d in vols.values())
    return f"{len(vols)} volumes, {pages:,} pages, {edges} prerequisite links"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=["export", "check"])
    ap.add_argument("root", nargs="?", default=os.path.join("docs", "plan", "roadmap"))
    ap.add_argument("-o", "--yaml", default="roadmap.yaml", help="the catalogue to write or compare")
    a = ap.parse_args()
    vols, errs = parse(a.root)
    errs += check(vols)
    for e in errs:
        print(e)
    if errs:
        print(f"{summary(vols)}, {len(errs)} problems")
        return 1
    text = render(vols)
    if a.command == "export":
        with open(a.yaml, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"{a.yaml}: {summary(vols)}")
        return 0
    if os.path.exists(a.yaml):
        with open(a.yaml, encoding="utf-8") as f:
            current = f.read()
        if current != text:
            print(f"{a.yaml}: differs from the shelf files; run the export")
            return 1
        print(f"{a.yaml}: current")
    print(f"{summary(vols)}, 0 problems")
    return 0


if __name__ == "__main__":
    sys.exit(main())
