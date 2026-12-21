"""A2, Chapter 14, fig:nla-next-volumes. The volumes that build on A2, read from the roadmap tables.

The program reads the volume tables of docs/plan/roadmap/*.md (code, title, level, year, prerequisites, pages) and
keeps the volumes that list A2 among their prerequisites. It draws A2 on the left and these volumes on the right,
grouped by shelf, each with its other prerequisites in grey. It checks that the list is the eleven volumes A4, A6,
A17, C1, C4, G2, G3, G4, N4, N7 and P2.
"""

import re
from pathlib import Path

from mhb.figlib import FULL, figure, style, tint

ROADMAP = Path(__file__).resolve().parents[2] / "docs" / "plan" / "roadmap"
ROW = re.compile(r"^\| ([A-Z]\d+) \| ([^|]+) \| ([a-z]+) \|[^|]*\| ([^|]*) \| \d+ \|$")
VOLS = {}
for f in sorted(ROADMAP.glob("[A-Z]-*.md")):
    for line in f.read_text().splitlines():
        m = ROW.match(line.strip())
        if m:
            VOLS[m[1]] = (m[2].strip(), [p.strip() for p in m[4].split(",") if p.strip()])
NEXT = sorted((c for c, (_, pre) in VOLS.items() if "A2" in pre), key=lambda c: (c[0], int(c[1:])))
assert NEXT == ["A4", "A6", "A17", "C1", "C4", "G2", "G3", "G4", "N4", "N7", "P2"], NEXT

ALT = ("A graph with a box for A2 on the left and eleven boxes on the right, one above the other, joined to A2 by "
       "lines. The boxes read: A4 Rings, A6 Modules, A17 Matrix Analysis, C1 Numerical Analysis, C4 Optimization, "
       "G2 Classical Geometry, G3 Curves and Surfaces, G4 Manifolds, N4 Ordinary Differential Equations, "
       "N7 Functional Analysis and P2 Statistics. "
       "Beside each box the other prerequisites of that volume are written in grey.")

H = 0.42                                      # the half height of a box


@figure("a2-nla-next-volumes", size=(FULL, 3.6), aspect="auto", alt=ALT)
def next_volumes(c):
    c.view(-0.4, 10.6, -1.3, 10.2)
    c.rounded_rect(0, 4.5 - H, 1.6, 4.5 + H, 0.15, fill=tint("accent", 0.75), color="accent")
    c.text((0.8, 4.5), r"\textbf{A2}", size="small")
    gap = 0
    prev = None
    ys = []
    for code in NEXT:
        if prev is not None and code[0] != prev:
            gap += 0.25
        ys.append(9 - len(ys) * 0.95 - gap + 0.5)
        prev = code[0]
    shift = (max(ys) + min(ys)) / 2 - 4.5
    for code, y in zip(NEXT, ys, strict=True):
        y -= shift
        title, pre = VOLS[code]
        c.segment((1.6, 4.5), (3.4, y), color="muted", width=style.CONSTR)
        c.rounded_rect(3.4, y - H, 8.1, y + H, 0.15, fill=tint("accent", 0.92), color="muted", width=style.CONSTR)
        c.text((3.55, y), rf"\textbf{{{code}}} {title}", pos="right", size="footnotesize")
        other = [p for p in pre if p != "A2"]
        c.text((8.25, y), "with " + ", ".join(other), pos="right", size="footnotesize", color="muted")
