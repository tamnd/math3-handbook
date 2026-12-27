"""C7, front matter, fig:c7-chapter-graph. The twelve chapters of C7 in their five parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses or names the first. The program finds the uses
from the list of chapter prerequisites below, checks that they form no cycle, and draws only the arrows that do not
follow from a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also
checks the reading paths of the front matter section by section: each path contains every section that its sections
use. NAMED has the sections that name an earlier result only to compare with it, and a path can leave these out. Last
it checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Graph problems", 2: "Polyhedra and LP", 3: "Paths and trees", 4: "Flows and cuts", 5: "Matchings",
          6: "Matching polytope", 7: "Unimodularity", 8: "Matroids", 9: "Submodularity", 10: "LP rounding",
          11: "Semidefinite", 12: "Tours"}
PARTS = {"I": [1, 2], "II": [3, 4], "III": [5, 6], "IV": [7, 8, 9], "V": [10, 11, 12]}
MILESTONE = {12}  # the chapter that has the milestone
# The chapters that each chapter uses, from the section plans of docs/plan/84_c7.md, Sections 3 and 4.
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2], 6: [2, 3, 4, 5], 7: [1, 2, 4, 6], 8: [1, 2, 3, 7], 9: [1, 2, 4, 7, 8],
        10: [1, 2, 3], 11: [1, 10], 12: [1, 2, 3, 4, 5, 6, 7]}
assert all(u < c for c, us in USES.items() for u in us)   # no cycle: every use goes back


def reach(edges):
    """All pairs (a, b) with a path of the given edges from a to b."""
    out = set(edges)
    for _ in TITLES:
        out |= {(a, d) for a, b in out for c, d in out if b == c}
    return out


USED = {(u, c) for c, us in USES.items() for u in us}
FULL_REACH = reach(USED)
ARROWS = sorted((a, b) for a, b in USED if not any((a, m) in FULL_REACH and (m, b) in FULL_REACH for m in TITLES))
assert ARROWS == [(1, 2), (2, 3), (2, 5), (3, 4), (3, 10), (4, 6), (5, 6), (6, 7), (7, 8), (7, 12), (8, 9), (10, 11)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses. An empty list says that the section needs nothing
# before it, and a section that the list does not name uses the section before it.
SECTIONS = {c: 9 for c in TITLES}
SEC_USES = {
    (1, 5): [(1, 2)], (1, 6): [(1, 2)], (1, 7): [(1, 2)], (1, 8): [(1, 3), (1, 6)], (1, 9): [(1, 5)],
    (2, 1): [(1, 6)], (2, 2): [(1, 2), (2, 1)], (2, 3): [(1, 4)], (2, 4): [(2, 2), (2, 3)],
    (2, 6): [(2, 2), (2, 3), (2, 4)], (2, 7): [(2, 3), (2, 6)], (2, 8): [(1, 3), (2, 2), (2, 6)],
    (2, 9): [(2, 3), (2, 8)],
    (3, 1): [(1, 1)], (3, 2): [(2, 3), (3, 1)], (3, 3): [(2, 3), (3, 2)], (3, 4): [(3, 2)],
    (3, 5): [(2, 2), (2, 3), (2, 6), (2, 8)], (3, 6): [(1, 1), (1, 6), (2, 3), (3, 5)],
    (3, 7): [(2, 3), (3, 3), (3, 6)], (3, 8): [(3, 6), (3, 7)], (3, 9): [(3, 2), (3, 4), (3, 7)],
    (4, 1): [(1, 1)], (4, 2): [(2, 3), (4, 1)], (4, 4): [(3, 2), (4, 2)], (4, 5): [(3, 2), (4, 4)],
    (4, 6): [(1, 3), (3, 4), (4, 4)], (4, 7): [(4, 1), (4, 2)], (4, 8): [(4, 1)], (4, 9): [(4, 3), (4, 7), (4, 8)],
    (5, 1): [(1, 1)], (5, 2): [(2, 3), (5, 1)], (5, 3): [], (5, 4): [(2, 2), (2, 3), (5, 2)], (5, 5): [(5, 3), (5, 4)],
    (5, 6): [(5, 4), (5, 5)], (5, 7): [(1, 7), (5, 6)], (5, 8): [(1, 7), (5, 6)], (5, 9): [(5, 6), (5, 8)],
    (6, 1): [(2, 2)], (6, 2): [(2, 2), (2, 3), (2, 6)], (6, 3): [(2, 3), (2, 4), (5, 4), (5, 6), (6, 1), (6, 2)],
    (6, 4): [(2, 7), (5, 6), (6, 3)], (6, 5): [(2, 5), (6, 3)], (6, 6): [(5, 8), (6, 3)],
    (6, 7): [(2, 8), (4, 7), (6, 3), (6, 4)], (6, 8): [(2, 2), (2, 4), (3, 5), (6, 3)], (6, 9): [(2, 9), (6, 3), (6, 7)],
    (7, 1): [(2, 1)], (7, 2): [(1, 3), (1, 6), (2, 2), (7, 1)], (7, 3): [(2, 3), (2, 4), (2, 6), (7, 1)],
    (7, 4): [(2, 2), (7, 1), (7, 3)], (7, 5): [(4, 2), (7, 3)],
    (7, 6): [(2, 4), (6, 4), (7, 2)], (7, 7): [(2, 5), (7, 2)], (7, 8): [(2, 3), (2, 6), (7, 2)],
    (7, 9): [(2, 9), (7, 2), (7, 7)],
    (8, 4): [(2, 2), (2, 4), (2, 7), (2, 8), (3, 5), (8, 2)], (8, 5): [(8, 1), (8, 2), (8, 3)],
    (8, 6): [(8, 1), (8, 2), (8, 5)], (8, 7): [(8, 2), (8, 5), (8, 6)],
    (8, 8): [(2, 2), (2, 3), (2, 7), (7, 3), (7, 5), (8, 4), (8, 5), (8, 6)],
    (8, 9): [(1, 2), (8, 6), (8, 7)],
    (9, 1): [(4, 2)], (9, 2): [(4, 7), (8, 2), (9, 1)], (9, 3): [(2, 3), (2, 4), (8, 4), (9, 2)],
    (9, 5): [(2, 8), (9, 2), (9, 3), (9, 4)], (9, 6): [(9, 3), (9, 4), (9, 5)],
    (9, 7): [(2, 7), (7, 3), (7, 5), (8, 5), (8, 8), (9, 2), (9, 3), (9, 4)], (9, 8): [(1, 6), (9, 2)],
    (9, 9): [(9, 5), (9, 6), (9, 8)],
    (10, 1): [(1, 6), (2, 2), (2, 3)], (10, 2): [(1, 6), (10, 1)], (10, 3): [(2, 3), (10, 1)], (10, 4): [(10, 1)],
    (10, 5): [(1, 6), (2, 3), (3, 3), (10, 1), (10, 2)], (10, 6): [(1, 7), (10, 1), (10, 5)], (10, 7): [(1, 7), (10, 5)],
    (10, 8): [(10, 1)], (10, 9): [(10, 2), (10, 3), (10, 6), (10, 8)],
    (11, 1): [(1, 1), (1, 6)], (11, 3): [(1, 6), (11, 2)], (11, 5): [(11, 3)], (11, 6): [(11, 3)],
    (11, 7): [(10, 4), (11, 3)], (11, 8): [(11, 3), (11, 5)], (11, 9): [(11, 3), (11, 5)],
    (12, 1): [(1, 6)], (12, 2): [(1, 7), (12, 1)], (12, 3): [(5, 6), (12, 1), (12, 2)],
    (12, 4): [(1, 6), (2, 3), (2, 8), (4, 8), (12, 1)],
    (12, 5): [(2, 2), (3, 5), (5, 8), (6, 6), (12, 2), (12, 3), (12, 4)],
    (12, 6): [(3, 5), (7, 8), (12, 1), (12, 4), (12, 5)], (12, 7): [(1, 7), (12, 3), (12, 4), (12, 5)],
    (12, 8): [(5, 2), (5, 8), (12, 2), (12, 3)], (12, 9): [(7, 9), (12, 3), (12, 4), (12, 5), (12, 6)],
}
# Results that a section names only to compare with them, or in a remark that nothing later uses. A reading path can
# leave these out. Section 3.5 names the totally dual integral systems of Section 2.7 for a second way to its theorem.
# Chapter 4 names results of Chapter 3 beside its own, and Section 2.3 for another name of its conditions.
# Chapter 6 names the integer dual solutions of Section 5.7 and compares its loop with the algorithm of Section 5.5.
# Section 8.7 names the arborescences of Section 3.8 beside its spanning trees.
# Sections 10.2 and 10.8 name the ellipsoid method of Section 2.8, and Section 10.6 names the program of Section 3.6.
NAMED = {(3, 5): [(2, 7)], (4, 2): [(3, 2), (3, 6)], (4, 4): [(2, 3)], (4, 6): [(4, 5)], (4, 7): [(3, 8)], (4, 9): [(4, 6)],
         (6, 4): [(5, 7)], (6, 9): [(5, 5)], (7, 2): [(2, 4)], (7, 3): [(1, 4)], (7, 6): [(2, 9)], (7, 8): [(7, 7)],
         (8, 7): [(3, 8)], (10, 2): [(2, 8)], (10, 6): [(3, 6)], (10, 8): [(2, 8)],
         (12, 1): [(3, 6)], (12, 3): [(5, 8), (5, 9)], (12, 4): [(2, 9)], (12, 5): [(3, 6)]}
for uses in (SEC_USES, NAMED):   # every section uses and names only sections before it
    assert all(u < x and x[1] <= SECTIONS[x[0]] and u[1] <= SECTIONS[u[0]] for x, us in uses.items() for u in us)


def sec_uses(c, s):
    return set(SEC_USES.get((c, s), [(c, s - 1)] if s > 1 else []))


# The sections of a chapter use or name exactly the chapters that the chapter uses.
for c in SECTIONS:
    assert {u for s in range(1, SECTIONS[c] + 1) for u, _ in sec_uses(c, s) | set(NAMED.get((c, s), []))} - {c} \
        == set(USES.get(c, [])), c


def sections(*parts):
    """The sections named by whole chapters, by (chapter, section) pairs and by (chapter, first, last) ranges."""
    out = set()
    for p in parts:
        c, first, last = (p, 1, SECTIONS[p]) if isinstance(p, int) else (p[0], p[1], p[-1])
        out |= {(c, s) for s in range(first, last + 1)}
    return out


# The reading paths of the front matter contain every section that their sections use.
EDMONDS = sections((1, 1, 4), (1, 6, 7), (2, 1, 4), (2, 6), (2, 8), (3, 5), (4, 1, 2), (4, 7), (5, 1, 6), (6, 1, 3))
MAIN = EDMONDS | sections((4, 8), (5, 8), (6, 6), (12, 1, 5))
PATHS = {
    "milestone": MAIN,
    "approximation": sections((1, 1, 4), (1, 6, 7), (2, 1, 3), (3, 1, 3), (5, 1, 6), 10, 11, (12, 1, 3)),
    "matchings": sections((1, 1, 4), (1, 6, 7), 2, (3, 5), (4, 1, 2), (4, 7), 5, 6),
    "matroids": sections((1, 1, 4), (1, 6), (2, 1, 4), (2, 6, 8), (3, 5), (4, 1, 2), (4, 7), (7, 1), (7, 3), (7, 5), 8, 9),
    "C32": sections((1, 1, 4), (1, 6), 2, (3, 5), (5, 1, 6), (6, 1, 3), (6, 8), (10, 1), (10, 4), 11),
    "C33": sections((1, 1, 4), (1, 6, 7), 2, (3, 5), (4, 1, 2), (4, 7, 8), (5, 1, 6), (5, 8, 9), (6, 1, 4), (6, 6, 7), 7,
                    (12, 1, 6), (12, 9)),
    "C34": sections((1, 1, 4), (1, 6), (2, 1, 4), (2, 6, 8), (3, 1, 2), (3, 5), (4, 1, 2), (4, 4, 5), (4, 7), (5, 1, 2),
                    (7, 1), (7, 3), (7, 5), (8, 1, 6), (8, 8), 9),
    "one semester": MAIN | sections((2, 5), (2, 7), (7, 1, 3), (7, 5), (10, 1, 2), (11, 1, 3)),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Part I is the upper part of the first
# column, Part III and Part II are the first and the second row of the two columns next to it, Part V is the bottom row,
# and Part IV is the column on the right.
W, H = 5.0, 1.0
XS = [2.75, 8.5, 14.25, 20.75]
YS = [1.2, 3.8, 6.4]
AT = {1: (XS[0], YS[2]), 2: (XS[0], YS[1]), 3: (XS[1], YS[1]), 4: (XS[2], YS[1]), 5: (XS[1], YS[2]), 6: (XS[2], YS[2]),
      7: (XS[3], YS[2]), 8: (XS[3], YS[1]), 9: (XS[3], YS[0]), 10: (XS[1], YS[0]), 11: (XS[0], YS[0]),
      12: (XS[2], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 3.0, 5.5, 7.8), "II": (5.75, 3.0, 17.05, 5.2), "III": (5.75, 5.6, 17.05, 7.8),
         "IV": (17.9, 0.4, 23.6, 7.8), "V": (0.0, 0.4, 17.05, 2.6)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
# The arrow from 2 to 5 runs between the rows at the height GAP. The arrow from 7 to 12 leaves 7 at LEFT, and it runs in the
# LANE between the frames of Parts II and IV down to 12.
GAP, LEFT, LANE = 5.4, XS[3] - 1.6, 17.475
OUT = XS[0] + 1.6
ROUTE = {(2, 5): [(OUT, BOX[2][3] + g), (OUT, GAP), (XS[1], GAP), (XS[1], BOX[5][1] - g)],
         (7, 12): [(LEFT, BOX[7][1] - g), (LEFT, GAP), (LANE, GAP), (LANE, YS[0]), (BOX[12][2] + g, YS[0])]}
for a, b in ARROWS:
    if (a, b) in ROUTE:
        continue
    (ax, ay), (bx, by) = AT[a], AT[b]
    if ay == by:   # along a row
        d = 1 if ax < bx else -1
        ROUTE[a, b] = [(ax + d * (W / 2 + g), ay), (bx - d * (W / 2 + g), by)]
    else:          # along a column
        assert ax == bx, (a, b)
        d = 1 if ay < by else -1
        ROUTE[a, b] = [(ax, ay + d * (H / 2 + g)), (bx, by - d * (H / 2 + g))]


def meets(p, q, box):
    """Whether the segment from p to q, horizontal or vertical, meets the box."""
    (x0, y0), (x1, y1) = p, q
    return (min(x0, x1) <= box[2] and box[0] <= max(x0, x1) and min(y0, y1) <= box[3] and box[1] <= max(y0, y1))


def cross(p, q, r, s):
    """Whether a horizontal and a vertical segment cross."""
    if p[1] != q[1]:
        p, q, r, s = r, s, p, q
    return (p[1] == q[1] and r[0] == s[0] and min(p[0], q[0]) < r[0] < max(p[0], q[0])
            and min(r[1], s[1]) < p[1] < max(r[1], s[1]))


SEGS = {e: list(zip(pts, pts[1:])) for e, pts in ROUTE.items()}
assert all(p[0] == q[0] or p[1] == q[1] for segs in SEGS.values() for p, q in segs)
assert not any(meets(p, q, BOX[n]) for segs in SEGS.values() for p, q in segs for n in BOX)   # no arrow meets a box
assert not any(cross(*s, *t) for e in SEGS for f in SEGS if e < f for s in SEGS[e] for t in SEGS[f])

ALT = ("Twelve small boxes, one for each chapter of the book, with its number and a short title, in five labeled "
       "frames for the five parts. The box of Chapter 12, which has the milestone, is shaded. Part I is at the top left, "
       "with 1 above 2. To its right are two rows: Part III at the top with 5 and 6, and Part II below it with 3 and 4. "
       "Part V is the bottom row, with 11, 10 and 12 from left to right. Part IV is a column on the right, with 7 at the "
       "top, 8 in the middle and 9 at the bottom. Arrows go from 1 down to 2, from 2 right to 3 and from 3 right to 4. An "
       "arrow goes from 2 between the rows to 5, and from 5 right to 6. Arrows go from 4 up to 6, from 6 right to 7, and "
       "from 7 down to 8 and on to 9. An arrow goes from 3 down to 10, and from 10 left to 11. A long arrow goes from 7 "
       "between Parts II and IV down to 12.")


@figure("c7-front-chapter-graph", size=(FULL, 2.1), alt=ALT)
def chapter_graph(c):
    for p, (x0, y0, x1, y1) in FRAME.items():
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="muted", width=0.5, fill="white")
        c.text((x0 + 0.2, y1 - 0.4), f"Part {p}", pos="right", color="accent")
    for n, (x0, y0, x1, y1) in BOX.items():
        core = n in MILESTONE
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if core else "ink", width=0.6,
                       fill=tint("accent", 0.88) if core else "white")
        c.text(AT[n], f"{n} {TITLES[n]}")
    for a, b in ARROWS:
        pts = ROUTE[a, b]
        if len(pts) == 2:
            c.arrow(*pts, width=0.6)
        else:
            c.polyline(pts, width=0.6, arrow="->")
