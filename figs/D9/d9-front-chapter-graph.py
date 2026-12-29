"""D9, front matter, fig:d9-chapter-graph. The ten chapters of D9 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of chapter uses below, checks that they form no cycle, and draws only the arrows that do not follow from a chain
of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the reading
paths of the front matter section by section: each path contains every section that its sections use. Last it checks
the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "1 Fourier", 2: "2 Influences", 3: "3 Sensitivity", 4: "4 Noise", 5: "5 Testing",
          6: "6 Noise and norms", 7: "7 Juntas", 8: "8 Thresholds", 9: "9 Invariance", 10: "10 Majority"}
PARTS = {"I": [1, 2, 3], "II": [4, 5], "III": [6, 7, 8], "IV": [9, 10]}
COLOR = {"I": "series1", "II": "series2", "III": "series3", "IV": "series4"}
PART = {n: p for p, chs in PARTS.items() for n in chs}
MILESTONE = {10}  # the chapter that has the milestone
# The chapters that each chapter uses, from docs/plan/91_d9.md, Section 4.
USES = {2: [1], 3: [1, 2], 4: [1, 2], 5: [1, 2, 3, 4], 6: [1, 2, 4], 7: [1, 2, 3, 4, 5, 6], 8: [1, 2, 6, 7],
        9: [1, 2, 4, 6], 10: [2, 4, 9]}
assert all(u < c for c, us in USES.items() for u in us)   # no cycle: every use goes back


def reach(edges):
    """All pairs (a, b) with a path of the given edges from a to b."""
    out = set(edges)
    for _ in TITLES:
        out |= {(a, d) for a, b in out for c, d in out if b == c}
    return out


USED = {(u, c) for c, us in USES.items() for u in us}
ALL = reach(USED)
ARROWS = sorted((a, b) for a, b in USED if not any((a, m) in ALL and (m, b) in ALL for m in TITLES))
assert ARROWS == [(1, 2), (2, 3), (2, 4), (3, 5), (4, 5), (4, 6), (5, 7), (6, 7), (6, 9), (7, 8), (9, 10)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses. A section that the list does not name uses
# nothing: the opening sections, 7.8 and 8.7.
SECTIONS = {1: 8, 2: 8, 3: 8, 4: 8, 5: 9, 6: 8, 7: 8, 8: 7, 9: 8, 10: 8}
SEC_USES = {
    (1, 3): [(1, 2)], (1, 4): [(1, 3)], (1, 5): [(1, 3), (1, 4)], (1, 6): [(1, 3), (1, 4)], (1, 7): [(1, 3), (1, 4)],
    (1, 8): [(1, 3), (1, 4)],
    (2, 2): [(1, 2)], (2, 3): [(1, 3), (1, 4), (1, 5), (2, 2)], (2, 4): [(1, 4), (2, 3)], (2, 5): [(1, 4), (2, 3)],
    (2, 6): [(2, 2)], (2, 7): [(2, 2)], (2, 8): [(2, 3), (2, 4)],
    (3, 2): [(1, 3), (1, 4)], (3, 3): [(2, 2), (2, 3), (3, 2)], (3, 4): [(1, 3), (1, 4), (2, 3)],
    (3, 5): [(1, 3), (3, 2), (3, 3)], (3, 6): [(1, 2)], (3, 7): [(3, 6)], (3, 8): [(1, 3), (3, 3), (3, 5), (3, 7)],
    (4, 2): [(1, 3), (1, 4)], (4, 3): [(1, 6), (4, 2)], (4, 4): [(4, 2), (4, 3)], (4, 5): [(1, 4), (4, 4)],
    (4, 6): [(2, 3), (2, 5), (4, 4)], (4, 7): [(2, 3), (2, 5), (4, 2)], (4, 8): [(2, 7), (4, 2), (4, 3)],
    (5, 2): [(1, 3), (1, 4), (1, 5)], (5, 3): [(1, 4), (5, 2)], (5, 4): [(1, 3), (1, 4), (4, 2), (4, 4), (5, 2)],
    (5, 5): [(1, 4), (2, 3), (3, 2), (4, 2)], (5, 6): [(1, 4), (5, 5)],
    (5, 7): [(2, 2), (2, 5), (4, 7), (5, 5), (5, 6)], (5, 8): [(1, 4), (1, 5), (5, 6)],
    (5, 9): [(1, 3), (1, 4), (3, 2), (5, 6), (5, 7), (5, 8)],
    (6, 2): [(1, 3), (1, 4), (2, 3)], (6, 3): [(4, 2), (6, 2)], (6, 4): [(4, 2)], (6, 5): [(4, 2), (6, 4)],
    (6, 6): [(1, 4), (4, 2), (6, 5)], (6, 7): [(1, 4), (4, 6), (6, 2)], (6, 8): [(4, 2), (6, 2), (6, 3)],
    (7, 2): [(2, 3), (2, 4), (4, 2), (6, 3)], (7, 3): [(2, 3), (4, 2), (6, 5)],
    (7, 4): [(2, 3), (4, 2), (4, 8), (6, 5)], (7, 5): [(1, 4), (1, 5)], (7, 6): [(2, 3), (2, 4), (5, 5), (7, 2), (7, 5)],
    (7, 7): [(2, 7), (3, 4), (7, 5), (7, 6)],
    (8, 2): [(1, 3), (1, 4), (2, 3), (2, 8)], (8, 3): [(2, 2), (2, 8), (8, 2)], (8, 4): [(6, 8), (7, 2), (8, 2), (8, 3)],
    (8, 5): [(8, 3), (8, 4)], (8, 6): [(8, 3), (8, 5)],
    (9, 2): [(4, 2)], (9, 3): [(1, 3), (9, 2)], (9, 4): [(6, 5), (6, 6), (9, 2), (9, 3)], (9, 5): [(9, 2)],
    (9, 6): [(2, 3), (2, 8), (6, 2), (6, 8), (9, 3), (9, 5)], (9, 7): [(9, 5), (9, 6)], (9, 8): [(2, 3), (4, 2), (9, 6), (9, 7)],
    (10, 2): [(4, 3), (9, 2)], (10, 3): [(10, 2)], (10, 4): [(9, 2), (9, 3), (10, 2), (10, 3)],
    (10, 5): [(2, 3), (4, 2), (9, 2), (9, 3), (9, 8), (10, 4)], (10, 6): [(4, 3), (4, 4), (10, 5)],
    (10, 7): [(4, 2), (10, 2), (10, 5)], (10, 8): [(10, 2), (10, 4)],
}
assert all(u < x and x[1] <= SECTIONS[x[0]] and u[1] <= SECTIONS[u[0]] for x, us in SEC_USES.items() for u in us)
# The sections of a chapter use exactly the chapters that the chapter uses.
for ch in SECTIONS:
    assert {u for x, us in SEC_USES.items() if x[0] == ch for u, _ in us} - {ch} == set(USES.get(ch, [])), ch
assert {(ch, s) for ch, n in SECTIONS.items() for s in range(2, n + 1)} - set(SEC_USES) == {(1, 2), (7, 8), (8, 7)}


def sections(*parts):
    """The sections named by (chapter, section) pairs and by (chapter, first, last) ranges."""
    return {(p[0], s) for p in parts for s in range(p[1], p[-1] + 1)}


# The reading paths of the front matter contain every section that their sections use.
MILESTONE_PATH = sections((1, 2, 6), (2, 2, 4), (2, 8), (4, 2, 3), (6, 2, 3), (6, 8), (9, 2, 3), (9, 5, 8), (10, 2, 5))
PATHS = {
    "milestone": MILESTONE_PATH,
    "Huang's theorem": sections((1, 2, 5), (2, 2, 3), (3, 2, 8)),
    "voting": sections((1, 2, 6), (2, 2, 5), (2, 8), (4, 2, 6), (6, 2, 3), (6, 7, 8), (9, 2, 3), (9, 5, 8), (10, 2, 6)),
    "tests and learning": sections((1, 2, 6), (2, 2, 3), (2, 5), (3, 2), (4, 2, 4), (4, 7), (5, 2, 9)),
    "influences and juntas": sections((1, 2, 5), (2, 2, 4), (2, 6, 7), (3, 2), (3, 4), (4, 2), (5, 5), (6, 2, 5),
                                      (7, 2, 3), (7, 5, 7)),
    "sharp thresholds": sections((1, 2, 5), (2, 2, 4), (2, 8), (4, 2), (6, 2, 3), (6, 8), (7, 2), (8, 2, 6)),
    "noise sensitivity": sections((1, 2, 6), (2, 2, 3), (2, 7), (4, 2, 3), (4, 8), (6, 2, 5), (7, 3, 4)),
    "maximum cut": MILESTONE_PATH | sections((10, 7)),
    "one semester": sections((1, 2, 6), (2, 2, 8), (3, 2, 3), (3, 5, 8), (4, 2, 6), (5, 2, 3), (5, 5, 6),
                             (6, 2, 3), (6, 7, 8), (7, 2), (7, 5, 6), (8, 2, 5)),
}
for name, path in PATHS.items():
    missing = {u for x in path for u in SEC_USES.get(x, [])} - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box, in five columns and three rows.
W, H = 4.3, 1.3
XS = [2.2, 7.25, 12.3, 17.35, 22.4]
YS = [1.0, 3.3, 5.6]
AT = {1: (XS[0], YS[1]), 2: (XS[1], YS[1]), 3: (XS[1], YS[2]), 4: (XS[2], YS[1]), 5: (XS[2], YS[2]),
      6: (XS[3], YS[1]), 7: (XS[3], YS[2]), 8: (XS[4], YS[2]), 9: (XS[4], YS[1]), 10: (XS[4], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}

# Every arrow is straight, along a row or a column, from the edge of one box to the edge of the next, a gap away.
GAP = 0.1
ROUTE = {}
for a, b in ARROWS:
    (ax, ay), (bx, by) = AT[a], AT[b]
    if ay == by:
        ROUTE[a, b] = (ax + W / 2 + GAP, ay), (bx - W / 2 - GAP, by)
        assert abs(XS.index(ax) - XS.index(bx)) == 1 and ax < bx   # next columns, so no box lies between
    else:
        d = 1 if ay < by else -1
        assert ax == bx and abs(YS.index(ay) - YS.index(by)) == 1   # next rows
        ROUTE[a, b] = (ax, ay + d * (H / 2 + GAP)), (bx, by - d * (H / 2 + GAP))

ALT = ("Ten boxes, one for each chapter of the book, with its number, a short title and its part. The boxes of each "
       "part share a color. They stand in three rows. The top row has 3, 5, 7 and 8 from left to right. The middle row "
       "has 1, 2, 4, 6 and 9, and 1 stands far to the left. 3 is above 2, 5 above 4, 7 above 6 and 8 above 9. The "
       "bottom row has only 10, below 9. The box of Chapter 10, which has the milestone, has a thick frame. In the "
       "middle row arrows go right from 1 to 2, to 4, to 6 and to 9. In the top row arrows go right from 3 to 5, to 7 "
       "and to 8. Arrows go up from 2 to 3, from 4 to 5 and from 6 to 7. One arrow goes down from 9 to 10. No arrow "
       "joins 8 and 9.")


@figure("d9-front-chapter-graph", size=(FULL, 1.8), alt=ALT)
def chapter_graph(c):
    for n, (x0, y0, x1, y1) in BOX.items():
        col = COLOR[PART[n]]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color=col, width=1.8 if n in MILESTONE else 0.6, fill=tint(col, 0.88))
        x, y = AT[n]
        c.text((x, y + 0.27), TITLES[n], size="footnotesize")
        c.text((x, y - 0.27), f"Part {PART[n]}", size="footnotesize", color="muted")
    for p, q in ROUTE.values():
        c.arrow(p, q, width=0.6)
