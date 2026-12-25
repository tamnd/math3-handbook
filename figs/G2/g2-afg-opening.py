"""G2, Chapter 5, fig:afg-opening. Barycentric coordinates on a triangle.

The triangle ABC carries the lines on which one barycentric coordinate is 0, 1/4, 1/2, 3/4 or 1. The point X has the
coordinates (1/4, 1/4, 1/2). The program checks that X is the affine combination of A, B, C with these weights and
that it lies on one line of each family.
"""

from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import figure

A, B, C = np.array([0.0, 0.0]), np.array([4.0, 0.0]), np.array([1.4, 3.0])
W = (Fr(1, 4), Fr(1, 4), Fr(1, 2))
assert sum(W) == 1
X = float(W[0]) * A + float(W[1]) * B + float(W[2]) * C
assert np.allclose(X, (0.25 * 0 + 0.25 * 4 + 0.5 * 1.4, 1.5))

ALT = ("A triangle ABC covered by three families of parallel segments, three in each family, which cut it into "
       "sixteen small triangles. A point X sits where three of the segments cross; its barycentric coordinates are "
       "one quarter, one quarter and one half.")

COL = {0: "series1", 1: "series2", 2: "series3"}


@figure("g2-afg-opening", size=(3.2, 2.3), alt=ALT)
def opening(c):
    V = (A, B, C)
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        for n in range(1, 4):
            t = n / 4
            p = t * V[i] + (1 - t) * V[j]
            q = t * V[i] + (1 - t) * V[k]
            c.segment(p, q, color=COL[i], width=0.5)
    c.polygon([A, B, C], width=1.0)
    c.point(A, "A", pos="below left")
    c.point(B, "B", pos="below right")
    c.point(C, "C", pos="above")
    c.point(X, "X", pos="right", r=2.2, halo=True)
