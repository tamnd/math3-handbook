"""G2, Chapter 5, fig:afg-ceva. Three cevians through one point.

The point X has the barycentric coordinates (x, y, z) = (0.25, 0.35, 0.4) with respect to the triangle ABC. The lines
AX, BX, CX meet the opposite sides at P, Q, R. The program checks that the signed ratios BP/PC, CQ/QA, AR/RB are
z/y, x/z, y/x and that their product is 1.
"""

import numpy as np

from mhb.figlib import figure
from mhb.figlib.geom import intersect_lines

A, B, C = np.array([0.0, 0.0]), np.array([4.0, 0.0]), np.array([1.3, 2.9])
x, y, z = 0.25, 0.35, 0.4
X = x * A + y * B + z * C
P = intersect_lines(A, X - A, B, C - B)
Q = intersect_lines(B, X - B, C, A - C)
R = intersect_lines(C, X - C, A, B - A)


def ratio(u, p, v):
    """The signed ratio up/pv of three collinear points: p - u = r (v - p)."""
    d = v - p
    return float((p - u) @ d / (d @ d))


r1, r2, r3 = ratio(B, P, C), ratio(C, Q, A), ratio(A, R, B)
assert np.isclose(r1, z / y) and np.isclose(r2, x / z) and np.isclose(r3, y / x)
assert np.isclose(r1 * r2 * r3, 1.0)

ALT = ("A triangle ABC with a point X inside. Segments from each vertex through X end on the opposite side, at P on "
       "BC, Q on CA and R on AB.")


@figure("g2-afg-ceva", size=(3.2, 2.3), alt=ALT)
def ceva(c):
    c.polygon([A, B, C], width=1.0)
    for v, w in ((A, P), (B, Q), (C, R)):
        c.segment(v, w, color="accent", width=0.8)
    for p, n, pos in ((A, "A", "below left"), (B, "B", "below right"), (C, "C", "above"),
                      (P, "P", "above right"), (Q, "Q", "above left"), (R, "R", "below")):
        c.point(p, n, pos=pos)
    c.point(X, color="accent")
    c.label(X, "X", pos=250, gap=8.0, color="accent")  # in the widest gap between the three lines through X
