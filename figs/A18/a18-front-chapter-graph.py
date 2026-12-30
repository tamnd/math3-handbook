"""A18, front matter, fig:a18-chapter-graph. The twelve chapters of A18 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program takes the chapters that
each chapter uses from docs/plan/100_a18.md, Section 4, checks that they form no cycle, and keeps only the arrows that
do not follow from a chain of others (the transitive reduction). It checks that these are the fourteen arrows of the
plan, that they give back every use, and that Chapters 1, 3 and 6 are the only chapters with no arrow in. Last it
checks the drawing: no arrow runs through a box, no two arrows cross, and no two arrows at one box overlap.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, tint  # noqa: E402

# The short title of each chapter, on two lines.
TITLES = {1: ("1 Weyl", "algebra"), 2: ("2 Ore and", "fractions"), 3: ("3 Prime", "rings"),
          4: ("4 Goldie's", "theorem"), 5: ("5 Jacobson", "density"), 6: ("6 Cyclic", "algebras"),
          7: ("7 Skew and", "quantum"), 8: ("8 Polynomial", "identities"), 9: ("9 Central", "polynomials"),
          10: ("10 GK", "dimension"), 11: ("11 Holonomic", "modules"), 12: ("12 Köthe and", "Kaplansky")}
PARTS = {"I": ("Fractions", [1, 2, 3, 4]), "II": ("Structure", [5, 6, 7]),
         "III": ("Identities and growth", [8, 9, 10]), "IV": ("Modules and conjectures", [11, 12])}
COLOR = {"I": "series1", "II": "series2", "III": "series3", "IV": "series4"}
PART = {n: p for p, (_, chs) in PARTS.items() for n in chs}
assert sorted(PART) == sorted(TITLES) == list(range(1, 13))
MILESTONE = {4}   # Goldie's theorem

# The chapters that each chapter uses, from docs/plan/100_a18.md, Section 4.
USES = {2: [1], 4: [2, 3], 5: [1, 3], 7: [1], 8: [1, 3, 5], 9: [2, 5, 6, 8], 10: [1, 2, 7], 11: [1], 12: [3, 8]}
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
assert ARROWS == sorted([(1, 2), (2, 4), (3, 4), (1, 5), (3, 5), (1, 7), (5, 8), (2, 9), (6, 9), (8, 9), (2, 10),
                         (7, 10), (1, 11), (8, 12)])
assert reach(ARROWS) == ALL                      # the arrows give back every use, and nothing more
assert all(not (reach(set(ARROWS) - {e}) >= ALL) for e in ARROWS)   # and none of them can go
assert {n for n in TITLES if not any(b == n for _, b in ARROWS)} == {1, 3, 6}
assert {(1, 8), (3, 8)} <= ALL - set(ARROWS)     # Chapter 8 uses 1 and 3 through Chapter 5
assert (1, 5) in ARROWS and (3, 5) in ARROWS and (5, 8) in ARROWS

# The layout in inches: (x, y) is the center of a chapter box, in five columns and three rows.
W, H = 0.8, 0.46
DX, DY = 1.1, 0.8
CELL = {11: (0, 2), 1: (1, 2), 5: (3, 2), 12: (4, 2),
        7: (0, 1), 4: (2, 1), 3: (3, 1), 8: (4, 1),
        10: (0, 0), 2: (1, 0), 9: (3, 0), 6: (4, 0)}
assert len(set(CELL.values())) == len(CELL) == 12
AT = {n: (i * DX, j * DY) for n, (i, j) in CELL.items()}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}

# Every arrow is straight, on the line between the centers, from the edge of one box to the edge of the other, a gap
# away from each.
GAP = 0.05


def edge(n, toward, gap):
    """The point where the line from the center of box n toward a point leaves the box, moved out by gap."""
    (x, y), (u, v) = AT[n], toward
    dx, dy = u - x, v - y
    t = min(W / 2 / abs(dx) if dx else math.inf, H / 2 / abs(dy) if dy else math.inf)
    d = math.hypot(dx, dy)
    return x + dx * t + gap * dx / d, y + dy * t + gap * dy / d


ROUTE = {(a, b): (edge(a, AT[b], GAP), edge(b, AT[a], GAP)) for a, b in ARROWS}


def meets(p, q, box, m):
    """Whether the segment pq meets the box made larger by m on every side (Liang and Barsky)."""
    x0, y0, x1, y1 = box[0] - m, box[1] - m, box[2] + m, box[3] + m
    t0, t1 = 0.0, 1.0
    dx, dy = q[0] - p[0], q[1] - p[1]
    for pp, qq in ((-dx, p[0] - x0), (dx, x1 - p[0]), (-dy, p[1] - y0), (dy, y1 - p[1])):
        if pp == 0:
            if qq < 0:
                return False
        elif pp < 0:
            t0 = max(t0, qq / pp)
        else:
            t1 = min(t1, qq / pp)
    return t0 <= t1


def cross(a, b, c, d):
    def o(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return o(a, b, c) * o(a, b, d) < 0 and o(c, d, a) * o(c, d, b) < 0


for (a, b), (p, q) in ROUTE.items():
    assert math.dist(p, q) > 0.15, (a, b)   # room for the tip
    for n, box in BOX.items():
        if n not in (a, b):
            assert not meets(p, q, box, 0.1), (a, b, n)   # no arrow comes within 0.1 inch of another box
for e, f in [(e, f) for e in ARROWS for f in ARROWS if e < f]:
    if not set(e) & set(f):
        assert not cross(*ROUTE[e], *ROUTE[f]), (e, f)
    else:   # two arrows at one box leave it at different angles
        s = (set(e) & set(f)).pop()
        u, v = [AT[(set(g) - {s}).pop()] for g in (e, f)]
        ang = [math.atan2(w[1] - AT[s][1], w[0] - AT[s][0]) for w in (u, v)]
        assert abs(math.remainder(ang[0] - ang[1], math.tau)) > 0.3, (e, f)

# The key of the parts, in two rows under the chapters: a swatch, the number of the part and its name.
KEY_Y = [-0.56, -0.8]
KEY_X = [-0.1, 2.65]
KEY = {"I": (KEY_X[0], KEY_Y[0]), "II": (KEY_X[1], KEY_Y[0]), "III": (KEY_X[0], KEY_Y[1]), "IV": (KEY_X[1], KEY_Y[1])}

ALT = ("Twelve boxes, one for each chapter of the book, with its number and a short title. The boxes of each part "
       "share a color, and a key under them names the four parts: Part I Fractions, Part II Structure, Part III "
       "Identities and growth, Part IV Modules and conjectures. The boxes stand in three rows of five places, and "
       "the middle place of the top and bottom rows and the second place of the middle row are empty. The top row "
       "has 11, 1, 5 and 12 from left to right, the middle row 7, 4, 3 and 8, the bottom row 10, 2, 9 and 6. The box "
       "of Chapter 4, Goldie's theorem, has a thick frame. From 1 arrows go left to 11, down to the left to 7, down "
       "to 2 and right to 5. From 2 arrows go left to 10, up to the right to 4 and right to 9. An arrow goes down "
       "from 7 to 10. From 3 arrows go left to 4 and up to 5. An arrow goes down to the right from 5 to 8. From 8 "
       "arrows go up to 12 and down to the left to 9. An arrow goes left from 6 to 9.")


@figure("a18-front-chapter-graph", size=(FULL, 2.7), alt=ALT)
def chapter_graph(c):
    for n, (x0, y0, x1, y1) in BOX.items():
        col = COLOR[PART[n]]
        c.rounded_rect(x0, y0, x1, y1, 0.06, color=col, width=1.8 if n in MILESTONE else 0.6, fill=tint(col, 0.88))
        x, y = AT[n]
        c.text((x, y + 0.1), TITLES[n][0], size="footnotesize")
        c.text((x, y - 0.1), TITLES[n][1], size="footnotesize")
    for p, q in ROUTE.values():
        c.arrow(p, q, width=0.6)
    for p, (x, y) in KEY.items():
        col = COLOR[p]
        c.rounded_rect(x - 0.15, y - 0.07, x + 0.15, y + 0.07, 0.03, color=col, width=0.6, fill=tint(col, 0.88))
        c.text((x + 0.2, y), f"Part {p}", pos="right", size="footnotesize")
        c.text((x + 0.72, y), PARTS[p][0], pos="right", size="footnotesize")
