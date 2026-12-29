"""C13, front matter, fig:c13-chapter-graph. The eleven chapters of C13 and the arrows between them.

An arrow from one chapter to another says that a proof or a definition of the second chapter uses the first. The
program finds the uses of chapters from the uses of sections in docs/plan/103_c13.md, Section 4, and checks that they
form no cycle. It draws only the arrows that do not follow from a chain of others (the transitive reduction), and
checks that these are the arrows of the plan and that they give back every use. It checks the reading paths of the
front matter section by section: each path contains every section that its sections use. Last it checks the drawing:
no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "1 Integration", 2: "2 Sampling", 3: "3 Variance", 4: "4 Importance", 5: "5 Quasi-random",
          6: "6 General chains", 7: "7 Metropolis", 8: "8 Convergence", 9: "9 Gradients", 10: "10 Particles",
          11: "11 Multilevel"}
PARTS = {"I": [1, 2, 3, 4, 5], "II": [6, 7, 8], "III": [9, 10, 11]}
COLOR = {"I": "series1", "II": "series2", "III": "series3"}
PART = {n: p for p, chs in PARTS.items() for n in chs}
MILESTONE = {8}  # the chapter that has the milestone

# Every chapter has nine sections. The sections that each section uses, from the table of docs/plan/103_c13.md,
# Section 4. A section that the list does not name uses nothing, or proves nothing that a later section uses.
SECTIONS = {ch: 9 for ch in TITLES}
SEC_USES = {
    (1, 2): [], (1, 3): [(1, 2)], (1, 4): [(1, 2)], (1, 5): [(1, 3)], (1, 6): [], (1, 7): [(1, 3)],
    (1, 8): [(1, 2), (1, 6)],
    (2, 2): [], (2, 3): [], (2, 4): [], (2, 5): [(2, 4)], (2, 6): [(2, 4)], (2, 7): [(2, 4)], (2, 8): [(2, 3)],
    (3, 2): [(1, 2)], (3, 3): [(1, 3)], (3, 4): [(1, 2)], (3, 5): [(3, 4), (1, 8)], (3, 6): [(3, 4)],
    (3, 7): [(3, 2)],
    (4, 2): [(1, 2)], (4, 3): [(4, 2), (1, 3)], (4, 4): [(4, 2), (4, 3)], (4, 5): [(4, 3)], (4, 6): [(4, 2), (1, 5)],
    (4, 7): [(4, 6)], (4, 8): [(4, 2)],
    (5, 2): [], (5, 3): [(5, 2)], (5, 4): [(5, 2)], (5, 5): [(5, 2)], (5, 6): [(5, 2)], (5, 7): [],
    (5, 8): [(5, 7), (1, 3)],
    (6, 2): [], (6, 3): [(6, 2)], (6, 4): [(6, 3)], (6, 5): [(6, 4)], (6, 6): [(6, 5)], (6, 7): [(6, 6)],
    (6, 8): [(6, 4)],
    (7, 2): [(6, 2)], (7, 3): [(7, 2), (6, 3)], (7, 4): [(7, 2)], (7, 5): [(7, 4)], (7, 6): [(7, 5)],
    (7, 7): [(7, 2)],
    (8, 2): [(6, 2)], (8, 3): [(8, 2), (6, 3)], (8, 4): [(8, 3)], (8, 5): [(8, 3), (7, 3), (6, 8)], (8, 6): [(8, 3)],
    (8, 7): [], (8, 8): [(8, 3), (8, 6), (8, 7)],
    (9, 2): [], (9, 3): [(9, 2)], (9, 4): [(9, 3)], (9, 5): [(7, 2)], (9, 6): [], (9, 7): [(9, 6), (7, 2)],
    (10, 2): [], (10, 3): [(10, 2), (4, 2)], (10, 4): [], (10, 5): [(10, 3), (10, 4)], (10, 6): [(10, 5)],
    (10, 7): [(10, 5), (4, 5)], (10, 8): [(10, 5), (7, 2)],
    (11, 2): [], (11, 3): [], (11, 4): [(11, 2)], (11, 5): [(11, 4), (11, 3)], (11, 6): [(11, 4)],
}
NO_LINE = {(ch, 1) for ch in TITLES} | {(1, 9), (2, 9), (3, 8), (3, 9), (4, 9), (5, 9), (6, 9), (7, 8), (7, 9),
                                       (8, 9), (9, 8), (9, 9), (10, 9), (11, 7), (11, 8), (11, 9)}
ALL_SECTIONS = {(ch, s) for ch, n in SECTIONS.items() for s in range(1, n + 1)}
assert set(SEC_USES) | NO_LINE == ALL_SECTIONS and not set(SEC_USES) & NO_LINE
assert all(u in ALL_SECTIONS and u not in NO_LINE for us in SEC_USES.values() for u in us)
# A section uses only earlier sections of its own chapter, and sections of earlier chapters: no cycle.
assert all(u < x for x, us in SEC_USES.items() for u in us)

# The chapters that each chapter uses, found from the sections.
USES = {ch: sorted({u for x, us in SEC_USES.items() if x[0] == ch for u, _ in us} - {ch}) for ch in TITLES}
assert USES == {1: [], 2: [], 3: [1], 4: [1], 5: [1], 6: [], 7: [6], 8: [6, 7], 9: [7], 10: [4, 7], 11: []}


def reach(edges):
    """All pairs (a, b) with a path of the given edges from a to b."""
    out = set(edges)
    for _ in TITLES:
        out |= {(a, d) for a, b in out for c, d in out if b == c}
    return out


USED = {(u, c) for c, us in USES.items() for u in us}
ALL = reach(USED)
ARROWS = sorted((a, b) for a, b in USED if not any((a, m) in ALL and (m, b) in ALL for m in TITLES))
assert ARROWS == [(1, 3), (1, 4), (1, 5), (4, 10), (6, 7), (7, 8), (7, 9), (7, 10)]   # the column of the plan
assert reach(USED) == reach(ARROWS)   # every use is an arrow or a chain of arrows


def sections(*parts):
    """The sections named by (chapter,) for a whole chapter, (chapter, section) and (chapter, first, last)."""
    out = set()
    for p in parts:
        first, last = (1, SECTIONS[p[0]]) if len(p) == 1 else (p[1], p[-1])
        out |= {(p[0], s) for s in range(first, last + 1)}
    return out


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections((1, 2, 3), (6, 2, 4), (6, 8), (7, 2, 3), (8, 2, 3), (8, 5, 8)),
    "ergodic theorem": sections((6, 2, 7)),
    "independent points": sections((1,), (2,), (3,), (4,)),
    "quasi-Monte Carlo": sections((1, 2, 3), (1, 6), (1, 8), (3, 4, 5), (5,)),
    "high dimension": sections((6, 2, 3), (7, 2), (8, 2, 3), (9,)),
    "filtering": sections((1, 2, 3), (4, 2, 5), (6, 2), (7, 2), (10,)),
    "finance": sections((1,), (3,), (4,), (11,)),
    "one semester": (sections((1,), (2,), (3,), (4,), (6,), (7,), (8,))
                     - {(1, 7), (2, 8), (4, 8), (6, 9), (7, 8), (8, 9)}),
}
for name, path in PATHS.items():
    missing = {u for x in path for u in SEC_USES.get(x, [])} - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box, in five columns and three rows.
W, H = 4.3, 1.3
XS = [2.2, 7.25, 12.3, 17.35, 22.4]
YS = [1.0, 3.3, 5.6]
AT = {1: (XS[0], YS[1]), 2: (XS[0], YS[2]), 3: (XS[1], YS[2]), 4: (XS[1], YS[1]), 5: (XS[1], YS[0]),
      10: (XS[2], YS[1]), 6: (XS[3], YS[2]), 7: (XS[3], YS[1]), 9: (XS[3], YS[0]), 8: (XS[4], YS[1]),
      11: (XS[4], YS[0])}
assert len(set(AT.values())) == len(TITLES) == len(AT)
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}

# An arrow along a row or a column joins two boxes in next columns or next rows, from edge to edge, a gap away.
# The two arrows from Chapter 1 to the rows above and below run from the top or the bottom of box 1, near its
# right end, to the bottom or the top of the other box, near its left end.
GAP, INSET = 0.1, 0.4
ROUTE = {}
for a, b in ARROWS:
    (ax, ay), (bx, by) = AT[a], AT[b]
    if ay == by:
        d = 1 if ax < bx else -1
        assert abs(XS.index(ax) - XS.index(bx)) == 1   # next columns, so no box lies between
        ROUTE[a, b] = (ax + d * (W / 2 + GAP), ay), (bx - d * (W / 2 + GAP), by)
    elif ax == bx:
        d = 1 if ay < by else -1
        assert abs(YS.index(ay) - YS.index(by)) == 1   # next rows
        ROUTE[a, b] = (ax, ay + d * (H / 2 + GAP)), (bx, by - d * (H / 2 + GAP))
    else:
        d = 1 if ay < by else -1
        assert XS.index(bx) - XS.index(ax) == 1 and abs(YS.index(ay) - YS.index(by)) == 1
        ROUTE[a, b] = (ax + W / 2 - INSET, ay + d * (H / 2 + GAP)), (bx - W / 2 + INSET, by - d * (H / 2 + GAP))


def inside(p, box, pad=0.0):
    x0, y0, x1, y1 = box
    return x0 - pad < p[0] < x1 + pad and y0 - pad < p[1] < y1 + pad


# No arrow runs through a box: 200 points on each arrow stay out of every box.
for (a, b), (p, q) in ROUTE.items():
    for k in range(201):
        t = k / 200
        pt = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
        assert not any(inside(pt, box) for box in BOX.values()), (a, b, pt)


def cross(s, t):
    """True if the open segments s and t cross."""
    (p1, p2), (p3, p4) = s, t

    def orient(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

    return (orient(p1, p2, p3) * orient(p1, p2, p4) < 0) and (orient(p3, p4, p1) * orient(p3, p4, p2) < 0)


SEGS = list(ROUTE.values())
assert not any(cross(SEGS[i], SEGS[j]) for i in range(len(SEGS)) for j in range(i))

ALT = ("Eleven boxes, one for each chapter of the book, with its number, a short title and its part. The boxes of each "
       "part share a color. They stand in five columns and three rows. The first column has 2 above 1. The second "
       "column has 3, 4 and 5 from top to bottom. The third column has only 10, in the middle row. The fourth column "
       "has 6, 7 and 9 from top to bottom, and the fifth column has 8 in the middle row and 11 below it. The box of "
       "Chapter 8, which has the milestone, has a thick frame. Arrows go from 1 up to 3, right to 4 and down to 5, "
       "and from 4 right to 10. Arrows go from 6 down to 7, from 7 down to 9, from 7 right to 8 and from 7 left to "
       "10. No arrow touches 2 or 11.")


@figure("c13-front-chapter-graph", size=(FULL, 1.8), alt=ALT)
def chapter_graph(c):
    for n, (x0, y0, x1, y1) in BOX.items():
        col = COLOR[PART[n]]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color=col, width=1.8 if n in MILESTONE else 0.6, fill=tint(col, 0.88))
        x, y = AT[n]
        c.text((x, y + 0.27), TITLES[n], size="footnotesize")
        c.text((x, y - 0.27), f"Part {PART[n]}", size="footnotesize", color="muted")
    for p, q in ROUTE.values():
        c.arrow(p, q, width=0.6)
