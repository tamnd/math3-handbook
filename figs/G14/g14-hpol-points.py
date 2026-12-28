"""G14, Chapter 9, fig:hpol-points. Three points in general position and three points on a line, with H_X(m).

H_X(m) is the rank of the values of the monomials of degree m at the three points.
"""

from itertools import combinations_with_replacement

import numpy as np

from mhb.figlib import FULL, figure

GENERAL = [(-1.0, -0.6), (1.2, -0.9), (0.3, 1.0)]
LINE = [(-1.2, -0.7), (0.2, 0.0), (1.4, 0.6)]


def hilbert(points, m):
    p = np.array([(1.0, x, y) for x, y in points])
    monomials = list(combinations_with_replacement(range(3), m))
    return int(np.linalg.matrix_rank([[np.prod([q[i] for i in e]) for e in monomials] for q in p], tol=1e-9))


VALUES = [[hilbert(x, m) for m in range(4)] for x in (GENERAL, LINE)]
assert VALUES == [[1, 3, 3, 3], [1, 2, 3, 3]]

ALT = ("Two pictures. Left: three points, no line through all three, and the three lines through two of them. The values "
       "of the Hilbert function are 1, 3, 3, 3. Right: three points on one line, with the values 1, 2, 3, 3.")


@figure("g14-hpol-points", size=(FULL, 2.2), alt=ALT)
def points(c):
    for dx, pts, values in zip((0, 5.2), (GENERAL, LINE), VALUES):
        c.region([(dx + x, y) for x, y in ((-2.3, -1.5), (2.3, -1.5), (2.3, 1.5), (-2.3, 1.5))], color="muted", k=0.95,
                 edge="muted", width=0.5)
        pairs = ((0, 1), (1, 2), (0, 2)) if pts is GENERAL else ((0, 2),)
        for i, j in pairs:
            p, q = np.array(pts[i]), np.array(pts[j])
            d = 0.28 * (q - p) / np.linalg.norm(q - p)
            c.segment(tuple(p - d + (dx, 0)), tuple(q + d + (dx, 0)), color="muted", width=0.8)
        for x, y in pts:
            c.point((dx + x, y), color="series1", r=3.2)
        c.label((dx, -1.6), r"H_X(m) = " + r",\ ".join(map(str, values)) + r",\ \dots", pos="below", size="small")
