"""D2, Chapter 4, fig:qan-fano. The subspaces of F_2^3 of dimension 1 and 2.

Each nonzero vector of F_2^3 spans a line {0, v}, drawn as a point. Each plane through 0 holds three nonzero vectors,
drawn as a line through three points, or as the circle for the plane x_1 + x_2 + x_3 = 0. The method: the program
lists the 2-subspaces as the sets {v : a . v = 0} for the 7 nonzero a, checks that each has 3 nonzero vectors and
that each drawn line or circle holds exactly the points of one of them.
"""

import math
from itertools import product

from mhb.figlib import WIDE, figure, style

VEC = [v for v in product((0, 1), repeat=3) if any(v)]
PLANES = {a: frozenset(v for v in VEC if sum(x * y for x, y in zip(a, v)) % 2 == 0) for a in VEC}
assert all(len(p) == 3 for p in PLANES.values()) and len(set(PLANES.values())) == 7

A, B, C = (0.0, 2.6), (-1.5, 0.0), (1.5, 0.0)
POS = {
    (1, 0, 0): A, (0, 1, 0): B, (0, 0, 1): C,
    (1, 1, 0): ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2),
    (0, 1, 1): ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2),
    (1, 0, 1): ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2),
    (1, 1, 1): ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3),
}
STRAIGHT = [((1, 0, 0), (0, 1, 0)), ((0, 1, 0), (0, 0, 1)), ((1, 0, 0), (0, 0, 1)),
            ((1, 0, 0), (0, 1, 1)), ((0, 1, 0), (1, 0, 1)), ((0, 0, 1), (1, 1, 0))]
LINES = []
for p, q in STRAIGHT:
    r = tuple((x + y) % 2 for x, y in zip(p, q))
    LINES.append(frozenset({p, q, r}))
LINES.append(frozenset({(1, 1, 0), (0, 1, 1), (1, 0, 1)}))
assert set(LINES) == set(PLANES.values())
# the third point of each straight line lies on the segment
for p, q in STRAIGHT:
    r = tuple((x + y) % 2 for x, y in zip(p, q))
    (x1, y1), (x2, y2), (x3, y3) = POS[p], POS[q], POS[r]
    assert abs((x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)) < 1e-9

ALT = ("A triangle with corners 100 at the top, 010 at the bottom left and 001 at the bottom right. The midpoints of "
       "the sides are 110, 011 and 101, and the centre is 111. Six straight lines, the three sides and the three "
       "lines from a corner through the centre, and the circle through the three midpoints, each hold 3 points.")


@figure("d2-qan-fano", size=(WIDE, 2.2), alt=ALT)
def fano(c):
    for p, q in STRAIGHT:
        r = tuple((x + y) % 2 for x, y in zip(p, q))
        pts = sorted([POS[p], POS[q], POS[r]])
        c.segment(pts[0], pts[-1], color="ink", width=style.CTRL)
    g = POS[(1, 1, 1)]
    rad = ((POS[(0, 1, 1)][0] - g[0]) ** 2 + (POS[(0, 1, 1)][1] - g[1]) ** 2) ** 0.5
    c.circle(g, rad, color="accent", width=style.VECTOR)
    for v, p in POS.items():
        c.point(p, color="ink")
        if v == (1, 1, 1):
            c.text(p, "111", pos=0, size="footnotesize", gap=5.5)
            continue
        ang = math.degrees(math.atan2(p[1] - g[1], p[0] - g[0]))
        c.text(p, "".join(map(str, v)), pos=round(ang), size="footnotesize")
