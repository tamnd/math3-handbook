#!/usr/bin/env python3
"""Export the roadmap of Math 3.0 to roadmap.yaml, and check it.

The roadmap is a folder of Markdown shelf files (S-school.md, F-foundations.md, ...). Each volume
in a shelf file is a level-3 heading "### <code> <title>" followed by one fenced YAML block. This
script reads those blocks and writes the catalogue roadmap.yaml at the root of the handbook.

usage:
  uv run --with pyyaml python tools/roadmap_export.py export [ROADMAP_DIR] [-o roadmap.yaml]
  uv run --with pyyaml python tools/roadmap_export.py check  [ROADMAP_DIR] [--yaml roadmap.yaml]
  uv run --with pyyaml python tools/roadmap_export.py sums   [ROADMAP_DIR]

ROADMAP_DIR defaults to docs/plan/roadmap. `check` validates the blocks (fields, levels, unique
codes, prerequisites that exist and respect the level order, no cycles) and, when the file given
by --yaml exists, fails if it differs from what `export` would write.

`sums` computes the volume counts and the page sums of the roadmap text again from the blocks. It
prints only the rows that are wrong, and fails if there are any. It reads the totals of the shelf
files, volumes.md, phases.md, paths.md, the largest closures of graph.md, and the numbers of
docs/roadmap.md and docs/plan/00_README.md. Run it after each change of a budget.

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


COUNT = r"(\d+) volumes?(?:,| and) ([\d,]+) pages"


def cells(text, n):
    """The rows of the Markdown tables of text that have n cells."""
    for line in text.split("\n"):
        row = [c.strip() for c in line.strip().split("|")[1:-1]]
        if len(row) == n:
            yield row


def section(text, title):
    """The part of text from the level-2 heading that starts with title to the next one."""
    m = re.search(rf"^## {re.escape(title)}.*?(?=^## |\Z)", text, re.M | re.S)
    return m.group(0) if m else ""


def codes_in(text):
    """The codes in text, in order; "F15 to F23" gives all codes of the range."""
    out = []
    for shelf, a, b in re.findall(r"\b([A-Z])(\d+)(?: to [A-Z](\d+))?\b", text):
        out += [f"{shelf}{i}" for i in range(int(a), int(b or a) + 1)]
    return out


def sums(root, vols):
    """Return the rows of the roadmap text whose counts or page sums differ from the blocks."""
    bad, seen = [], set()
    pages = {c: d.get("pages") or 0 for c, d in vols.items()}

    def read(name):
        with open(os.path.join(root, name), encoding="utf-8") as f:
            return f.read()

    def total(codes):
        return sum(pages[c] for c in codes)

    def of(shelf=None, level=None, year=None):
        return [
            c
            for c, d in vols.items()
            if (shelf is None or c[0] == shelf)
            and (level is None or d["level"] == level)
            and (year is None or d.get("year") == year)
        ]

    def row(name, label, count, size, codes):
        """Compare one row: the count and the page sum in the text with the volumes in codes."""
        seen.add((name, label))
        codes = list(codes)
        unknown = [c for c in codes if c not in vols]
        if unknown:
            bad.append(f"{name}: {label}: unknown volumes {', '.join(unknown)}")
            return
        count, size = int(count), int(size.replace(",", ""))
        if (count, size) != (len(codes), total(codes)):
            bad.append(
                f"{name}: {label}: volumes {count}, pages {size:,}; "
                f"the blocks give volumes {len(codes)}, pages {total(codes):,}"
            )

    def about(name, label, text, pattern, value, unit):
        """Compare a rounded number of the text with value rounded to unit."""
        m = re.search(pattern, text)
        want = (value + unit // 2) // unit * unit
        if not m:
            bad.append(f"{name}: {label}: the number was not found")
        elif int(m.group(1).replace(",", "")) != want:
            bad.append(f"{name}: {label}: about {m.group(1)} pages; the blocks give about {want:,}")

    # The "Totals:" line of each shelf file.
    for path in sorted(glob.glob(os.path.join(root, "[A-Z]-*.md"))):
        name = os.path.basename(path)
        shelf = name[0]
        m = re.search(rf"^Totals: {COUNT}(.*)$", read(name), re.M)
        if not m:
            bad.append(f"{name}: no line with the totals")
            continue
        row(name, "total", m.group(1), m.group(2), of(shelf))
        for level in LEVELS:
            for n, size in re.findall(rf"\b{level} {COUNT}", m.group(3)):
                row(name, level, n, size, of(shelf, level))
        for year, n, size in re.findall(rf"\byear (\d): {COUNT}", m.group(3)):
            row(name, f"year {year}", n, size, of(shelf, "undergraduate", int(year)))

    # The two tables of totals and the lists of volumes.md.
    text = read("volumes.md")
    shelves = {f"{k} {v}": k for k, v in SHELF_NAME.items()}
    for label, n, size in cells(section(text, "Totals"), 3):
        if label in LEVELS:
            row("volumes.md", label, n, size, of(level=label))
        elif label in shelves:
            row("volumes.md", label, n, size, of(shelves[label]))
        elif label == "total":
            row("volumes.md", label, n, size, vols)
    listed = re.findall(r"^\| \[([A-Z]\d+)\].*\| ([\d,]+) \|$", text, re.M)
    for code, size in listed:
        row("volumes.md", code, 1, size, [code])
    for code in sorted(set(vols) - {c for c, _ in listed}, key=order_key):
        bad.append(f"volumes.md: {code}: no row")

    # The tables and the waves of phases.md.
    text = read("phases.md")
    undergraduate = {k: of(level="undergraduate", year=k - 2) for k in (4, 5, 6)}
    phases = {
        "1": ["A1", "A2"],
        "2": ["F1", "N1", "N2", "D1", "P1"],
        "4": undergraduate[4] + ["D11"],
        "5": undergraduate[5],
        "6": undergraduate[6],
        "7": of(level="graduate"),
        "8": of(level="research"),
        "S": of("S") + ["G24"],
    }
    rows = 0
    for label, _, _, n, size in cells(section(text, "The phases"), 5):
        if label[0] in phases:
            rows += 1
            row("phases.md", label, n, size, phases[label[0]])
        elif label == "Total":
            row("phases.md", label, n, size, vols)
    whole = total(vols)
    about("phases.md", "25 percent over", text, r"the map is about ([\d,]+) pages", whole * 5 // 4, 1000)
    about("phases.md", "10 percent over", text, r"within 10 percent, about ([\d,]+) pages", whole * 11 // 10, 1000)

    part = section(text, "Phase 4")
    tracks = {}
    for order, volume, track, _, _ in cells(part, 5):
        if order.isdigit():
            tracks.setdefault(track, []).append(volume.split()[0])
    for track, (n, size) in zip(sorted(tracks), re.findall(rf"has {COUNT}", part)):
        row("phases.md", f"Phase 4, track {track}", n, size, tracks[track])
    for k in "5678":
        found = []
        for wave, n, size, names in re.findall(
            rf"^\d+\. \*\*(Wave \w+).*?\({COUNT}\):\*\* (.*)$", section(text, f"Phase {k}"), re.M
        ):
            # Only the list counts: not the reasons before it, in parentheses, or after it.
            names = re.sub(r"\([^)]*\)", "", names)
            names = re.split(r"By shelf: |of wave 1a: ", names)[-1]
            names = re.split(r"\. (?=[A-Z])|, which needs", names)[0]
            found += codes_in(names)
            row("phases.md", f"Phase {k}, {wave}", n, size, codes_in(names))
        if sorted(found) != sorted(phases[k]):
            diff = sorted(set(found) ^ set(phases[k]), key=order_key)
            bad.append(f"phases.md: Phase {k}: volumes not in one wave each: {', '.join(diff)}")
    for order, label, n, size, _ in cells(section(text, "The school track"), 5):
        if order.isdigit():
            row("phases.md", label, n, size, codes_in(label))

    # The paths of paths.md, the closure in its text, and the largest closures of graph.md.
    text = read("paths.md")
    paths = 0
    for number, _, _, path, n, size in cells(section(text, "The paths"), 6):
        if number.isdigit():
            paths += 1
            row("paths.md", f"path {number}", n, size, codes_in(path))

    def closure(code):
        out, todo = set(), list(vols[code].get("prereqs") or [])
        while todo:
            c = todo.pop()
            if c not in out:
                out.add(c)
                todo += vols[c].get("prereqs") or []
        return out

    below = {c: closure(c) for c in vols}
    for code, n, size in re.findall(rf"the closure of ([A-Z]\d+): {COUNT}", text):
        # Here the school volumes do not count, and the volume itself does.
        road = [c for c in [code, *below.get(code, [])] if c[0] != "S"]
        row("paths.md", f"closure of {code}", n, size, road)
    listed = re.findall(rf"^- ([A-Z]\d+) [^:\n]*: {COUNT} before it", read("graph.md"), re.M)
    for code, n, size in listed:
        row("graph.md", f"closure of {code}", n, size, below.get(code, [code]))
    largest = sorted(vols, key=lambda c: -total(below[c]))[: len(listed)]
    if [c for c, _, _ in listed] != largest:
        bad.append(f"graph.md: the largest closures are those of {', '.join(largest)}, in this order")

    # The numbers of docs/roadmap.md and docs/plan/00_README.md.
    text = read(os.path.join("..", "..", "roadmap.md"))
    for n, size in re.findall(r"The roadmap has (\d+) volumes and ([\d,]+) pages", text):
        row("docs/roadmap.md", "The roadmap has", n, size, vols)
    for label, n, size in cells(section(text, "The numbers"), 3):
        if label in LEVELS or label == "total":
            row("docs/roadmap.md", label, n, size, vols if label == "total" else of(level=label))
    text = read(os.path.join("..", "00_README.md"))
    about("00_README.md", "The roadmap has", text, r"about ([\d,]+) pages of budget", whole, 100)

    # A row that this command no longer finds must not pass in silence.
    need = [("volumes.md", k) for k in [*LEVELS, *shelves, "total"]]
    need += [("docs/roadmap.md", k) for k in ["The roadmap has", *LEVELS, "total"]]
    if rows != len(phases):
        bad.append(f"phases.md: {rows} rows for the {len(phases)} phases with volumes")
    need += [("phases.md", k) for k in ["Total", "Phase 4, track 1", "Phase 4, track 2"]]
    bad += [f"{name}: {label}: no row" for name, label in need if (name, label) not in seen]
    for name, n in (("paths.md", paths), ("graph.md", len(listed))):
        if not n:
            bad.append(f"{name}: no rows with sums")
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=["export", "check", "sums"])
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
    if a.command == "sums":
        bad = sums(a.root, vols)
        for b in bad:
            print(b)
        return 1 if bad else 0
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
