"""F11, front matter, fig:f11-chapter-graph. The twelve chapters of F11 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of chapter uses below, checks that they form no cycle, and draws only the arrows that do not follow from a chain
of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the reading
paths of the front matter section by section: each path contains every section that its sections use. Last it checks
the drawing: no arrow runs through a box that is not one of its two ends, and no two arrows cross.
"""

import math

from mhb.figlib import FULL, figure, tint

TITLES = {1: "1 Type theory", 2: "2 Paths", 3: "3 Equivalences", 4: "4 Univalence", 5: "5 n-types",
          6: "6 Pushouts", 7: "7 Truncations", 8: "8 The circle", 9: "9 Hopf fibration", 10: "10 Freudenthal",
          11: "11 Structures", 12: "12 Lean"}
PARTS = {"I": [1, 2, 3], "II": [4, 5], "III": [6, 7], "IV": [8, 9, 10], "V": [11, 12]}
COLOR = {"I": "series1", "II": "series2", "III": "series3", "IV": "series4", "V": "series5"}
PART = {n: p for p, chs in PARTS.items() for n in chs}
assert sorted(PART) == sorted(TITLES)
MILESTONE = {10}  # the chapter that has the milestone
# The chapters that each chapter uses, from docs/plan/97_f11.md, Section 4.
USES = {2: [1], 3: [2], 4: [1, 2, 3], 5: [2, 3, 4], 6: [2, 3, 4], 7: [2, 3, 4, 5, 6], 8: [1, 2, 3, 4, 5, 6, 7],
        9: [2, 3, 4, 5, 6, 7, 8], 10: [3, 4, 6, 7, 8, 9], 11: [4, 5, 7], 12: [1, 2, 4, 5, 6]}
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
assert ARROWS == [(1, 2), (2, 3), (3, 4), (4, 5), (4, 6), (5, 7), (5, 12), (6, 7), (6, 12), (7, 8), (7, 11),
                  (8, 9), (9, 10)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses, from the plan. A section that the list does not
# name uses nothing: the opening sections and 1.2, 4.9, 6.9, 7.9, 8.8, 9.9, 10.8, 11.9, 12.6 and 12.8.
SECTIONS = {1: 8, 2: 8, 3: 8, 4: 9, 5: 8, 6: 9, 7: 9, 8: 8, 9: 9, 10: 8, 11: 9, 12: 8}


def s(text):
    """The pairs (chapter, section) of a list such as "2.4 3.5"."""
    return [tuple(int(k) for k in w.split(".")) for w in text.split()]


SEC_USES = {
    (1, 3): s("1.2"), (1, 4): s("1.2 1.3"), (1, 5): s("1.4"), (1, 6): s("1.3 1.4"),
    (1, 7): s("1.2 1.3 1.4 1.5 1.6"), (1, 8): s("1.3 1.6"),
    (2, 2): s("1.6"), (2, 3): s("2.2"), (2, 4): s("2.2 2.3"), (2, 5): s("2.4"), (2, 6): s("2.2 2.3"),
    (2, 7): s("1.4 1.5 2.4"), (2, 8): s("2.2"),
    (3, 2): s("2.3"), (3, 3): s("2.4 2.5"), (3, 4): s("2.4 2.5 3.3"), (3, 5): s("2.3 3.2 3.3 3.4"),
    (3, 6): s("3.5"), (3, 7): s("2.5 3.3 3.4 3.5"), (3, 8): s("2.5 3.4 3.7"),
    (4, 2): s("2.2 2.4 3.5 3.6"), (4, 3): s("3.7 4.2"), (4, 4): s("1.8 3.3 3.4 3.7 4.3"), (4, 5): s("3.5 4.4"),
    (4, 6): s("1.8 3.8 4.4"), (4, 7): s("3.4 4.2 4.4"), (4, 8): s("2.4 4.2 4.3"),
    (5, 2): s("4.2 4.4 4.5"), (5, 3): s("2.5 3.7 5.2"), (5, 4): s("2.7 3.7 5.2"), (5, 5): s("2.5 3.3 4.4 5.2"),
    (5, 6): s("3.4 4.5 5.3 5.5"), (5, 7): s("2.6 5.5"), (5, 8): s("4.2 4.8 5.2"),
    (6, 2): s("2.4 3.5 4.2 4.4"), (6, 3): s("3.5 4.4 4.6"), (6, 4): s("2.6 3.7 6.2 6.3"), (6, 5): s("6.3 6.4"),
    (6, 6): s("3.5 4.4"), (6, 7): s("2.4 4.2 6.2 6.3 6.6"), (6, 8): s("4.6 6.3 6.4 6.5 6.6"),
    (7, 2): s("5.2 5.3"), (7, 3): s("4.4 5.5 7.2"), (7, 4): s("2.6 4.2 5.6 7.3"), (7, 5): s("3.4 4.6 7.3"),
    (7, 6): s("3.4 4.7 5.6 7.5"), (7, 7): s("5.2 6.3 7.3"), (7, 8): s("5.5 6.4 6.5 7.5"),
    (8, 2): s("2.6 7.3 7.4"), (8, 3): s("4.2 6.2 6.7"), (8, 4): s("1.4 2.4 3.7 5.4 5.7 8.2 8.3"), (8, 5): s("8.4"),
    (8, 6): s("6.2 7.5 8.4 8.5"), (8, 7): s("3.7 5.4 6.3 6.7 8.2"),
    (9, 2): s("4.2 5.6 7.3 7.5 7.7 8.2"), (9, 3): s("7.4 7.5 9.2"), (9, 4): s("2.4 3.4 3.7"),
    (9, 5): s("7.3 7.5 8.2 9.4"), (9, 6): s("2.4 6.2 7.5"), (9, 7): s("4.2 6.5 6.7 9.6"),
    (9, 8): s("6.8 7.8 8.4 9.5 9.6 9.7"),
    (10, 2): s("6.4 7.5"), (10, 3): s("7.8"), (10, 4): s("4.2 6.3 7.3 10.2 10.3"), (10, 5): s("3.3 7.5 10.4"),
    (10, 6): s("7.4 8.2 9.5 10.5"), (10, 7): s("7.8 8.4 9.8 10.6"),
    (11, 2): s("5.2"), (11, 3): s("4.2 5.5 11.2"), (11, 4): s("5.3 11.3"), (11, 5): s("4.8 11.4"),
    (11, 6): s("4.4 11.3"), (11, 7): s("5.3 7.2 11.3 11.6"), (11, 8): s("7.2 11.3 11.6 11.7"),
    (12, 2): s("5.2"), (12, 3): s("6.2 6.4 12.2"), (12, 4): s("4.8 12.2"), (12, 5): s("2.8"),
    (12, 7): s("1.2 1.3 1.4 1.5 1.6"),
}
assert all(u < x and x[1] <= SECTIONS[x[0]] and u[1] <= SECTIONS[u[0]] for x, us in SEC_USES.items() for u in us)
# The sections of a chapter use exactly the chapters that the chapter uses.
for ch in SECTIONS:
    assert {u for x, us in SEC_USES.items() if x[0] == ch for u, _ in us} - {ch} == set(USES.get(ch, [])), ch
NO_LINE = set(s("1.2 4.9 6.9 7.9 8.8 9.9 10.8 11.9 12.6 12.8"))
assert {(ch, k) for ch, n in SECTIONS.items() for k in range(2, n + 1)} - set(SEC_USES) == NO_LINE


def sections(*parts):
    """The sections named by (chapter, section) pairs and by (chapter, first, last) ranges."""
    return {(p[0], k) for p in parts for k in range(p[1], p[-1] + 1)}


def chapters(*chs):
    """All sections of the chapters, the opening sections with them."""
    return {(ch, k) for ch in chs for k in range(1, SECTIONS[ch] + 1)}


# The reading paths of the front matter contain every section that their sections use. The course of one semester
# reads Chapter 12 without its proofs, so the check leaves Chapter 12 out of it.
PATHS = {
    "milestone": sections((1, 2, 6), (1, 8), (2, 2, 7), (3, 2, 8), (4, 2, 6), (5, 2, 7), (6, 2, 8), (7, 2, 5),
                          (7, 8), (8, 2, 4), (9, 4, 8), (10, 2, 7)),
    "circle": sections((1, 2, 6), (1, 8), (2, 2, 7), (3, 2, 8), (4, 2, 6), (5, 2, 7), (6, 2, 3), (6, 6, 7),
                       (7, 2, 4), (8, 2, 5)),
    "logic and sets": chapters(1, 2, 3, 4, 5) | sections((6, 2, 3), (6, 6), (7, 2, 7)),
    "categories": chapters(1, 2, 3, 4, 5, 11) | sections((6, 2, 3), (7, 2, 3)),
    "one semester": sections((1, 2, 8), (2, 2, 7), (3, 2, 8), (4, 2, 6), (5, 2, 7), (6, 2, 7), (7, 2, 5),
                             (8, 2, 5), (9, 4, 5)),
}
for name, path in PATHS.items():
    missing = {u for x in path for u in SEC_USES.get(x, [])} - path
    assert not missing, (name, missing)
assert (10, 7) in PATHS["milestone"]

# The layout, in the units of the canvas: (x, y) is the center of a chapter box, in five columns and three rows.
W, H = 4.3, 1.3
XS = [2.2, 7.25, 12.3, 17.35, 22.4]
YS = [1.0, 3.3, 5.6]
GRID = {1: (0, 1), 2: (0, 2), 3: (1, 2), 4: (2, 2), 5: (1, 1), 12: (2, 1), 6: (3, 1), 7: (2, 0), 11: (1, 0),
        8: (3, 0), 9: (4, 0), 10: (4, 1)}
assert len(set(GRID.values())) == len(GRID) == len(TITLES)
AT = {n: (XS[i], YS[j]) for n, (i, j) in GRID.items()}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}

# Each arrow is straight. It joins two boxes in next columns, next rows, or both (a diagonal of one cell). It starts
# and ends a gap away from the edges of its boxes.
GAP = 0.16


def exit_point(c, d):
    """The point where the ray from the center c in the direction d leaves the box at c, moved out by GAP."""
    dx, dy = d
    t = min((W / 2) / abs(dx) if dx else math.inf, (H / 2) / abs(dy) if dy else math.inf)
    n = math.hypot(dx, dy)
    return c[0] + t * dx + GAP * dx / n, c[1] + t * dy + GAP * dy / n


ROUTE = {}
for a, b in ARROWS:
    (ia, ja), (ib, jb) = GRID[a], GRID[b]
    assert max(abs(ia - ib), abs(ja - jb)) == 1, (a, b)   # neighbours in the grid, diagonals of one cell too
    (ax, ay), (bx, by) = AT[a], AT[b]
    d = (bx - ax, by - ay)
    ROUTE[a, b] = exit_point(AT[a], d), exit_point(AT[b], (-d[0], -d[1]))


def inside(p, box, margin=0.05):
    x0, y0, x1, y1 = box
    return x0 - margin < p[0] < x1 + margin and y0 - margin < p[1] < y1 + margin


def cross(p, q, r, t):
    """True when the segments pq and rt cross at a point inside both."""
    def orient(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (orient(p, q, r) * orient(p, q, t) < 0) and (orient(r, t, p) * orient(r, t, q) < 0)


for (a, b), (p, q) in ROUTE.items():
    assert not inside(p, BOX[a]) and not inside(q, BOX[b])
    for k in range(201):   # no arrow runs through a box, its own two boxes included
        pt = (p[0] + (q[0] - p[0]) * k / 200, p[1] + (q[1] - p[1]) * k / 200)
        assert not any(inside(pt, BOX[n]) for n in BOX), ((a, b), pt)
pairs = list(ROUTE.values())
for i in range(len(pairs)):
    for j in range(i + 1, len(pairs)):
        assert not cross(*pairs[i], *pairs[j]), (pairs[i], pairs[j])

ALT = ("Twelve boxes, one for each chapter of the book, with its number, a short title and its part. The boxes of "
       "each part share a color. They stand in three rows and five columns. The top row has 2, 3 and 4 from the "
       "left. The middle row has 1, 5, 12, 6 and 10. The bottom row has 11, 7, 8 and 9 from the second column on. "
       "The box of Chapter 10, which has the milestone, has a thick frame. An arrow goes up from 1 to 2, and arrows "
       "go right from 2 to 3 and from 3 to 4. From 4 two arrows go down on a slant, to 5 and to 6. Arrows go from 5 "
       "and from 6 to 12, which stands between them, and from 5 and from 6 down on a slant to 7. From 7 one arrow "
       "goes left to 11 and one goes right to 8. Then arrows go right from 8 to 9, and up from 9 to 10.")


@figure("f11-front-chapter-graph", size=(FULL, 1.8), alt=ALT)
def chapter_graph(c):
    for n, (x0, y0, x1, y1) in BOX.items():
        col = COLOR[PART[n]]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color=col, width=1.8 if n in MILESTONE else 0.6, fill=tint(col, 0.88))
        x, y = AT[n]
        c.text((x, y + 0.27), TITLES[n], size="footnotesize")
        c.text((x, y - 0.27), f"Part {PART[n]}", size="footnotesize", color="muted")
    for p, q in ROUTE.values():
        c.arrow(p, q, width=0.6)
