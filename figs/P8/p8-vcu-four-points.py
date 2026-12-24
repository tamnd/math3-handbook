"""P8, Chapter 9, fig:vcu-four-points. The two positions of four points, and the subset that no half-plane cuts out.

The positions are those of the test TestFourPoints of examples/P8/vc. The program lists the subsets that half-planes cut
out, with the lines through two points, and checks that exactly the full dots and the open dots are missing.
"""

import itertools

from mhb.figlib import FULL, figure

QUAD = [(0.0, 0.0), (4.0, 0.0), (5.0, 4.0), (0.0, 3.0)]
TRI = [(0.0, 0.0), (6.0, 0.0), (2.0, 5.0), (2.5, 1.5)]


def side(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def cut(ps):
    out = set()
    for i, j in itertools.permutations(range(4), 2):
        left = {k for k in range(4) if k not in (i, j) and side(ps[i], ps[j], ps[k]) > 0}
        out |= {frozenset(left | add) for add in (set(), {i}, {j}, {i, j})}
    return out


ALL = {frozenset(s) for k in range(5) for s in itertools.combinations(range(4), k)}
assert ALL - cut(QUAD) == {frozenset({0, 2}), frozenset({1, 3})}
assert ALL - cut(TRI) == {frozenset({0, 1, 2}), frozenset({3})}
assert len(cut(QUAD)) == len(cut(TRI)) == 14
# The crossing point of the diagonals: s(5, 4) = (4, 0) + t(-4, 3).
S = 12 / 31
CROSS = (5 * S, 4 * S)
assert abs(side(QUAD[1], QUAD[3], CROSS)) < 1e-12

ALT = ("(a) Four points at the corners of a quadrilateral. The diagonal between the two full dots crosses the diagonal "
       "between the two open dots. (b) Three full dots at the corners of a triangle, with an open dot inside.")


@figure("p8-vcu-four-points", size=(0.8 * FULL, 1.5), panels=2, alt=ALT)
def four(a, b):
    a.segment(QUAD[0], QUAD[2], color="accent", width=1.0)
    a.segment(QUAD[1], QUAD[3], color="ink", width=0.8, dash="dashed")
    b.polygon(TRI[:3], color="accent", width=1.0)
    for c, pts, full in ((a, QUAD, {0, 2}), (b, TRI, {0, 1, 2})):
        for i, p in enumerate(pts):
            c.point(p, color="accent" if i in full else "ink", r=2.2, hollow=i not in full)
