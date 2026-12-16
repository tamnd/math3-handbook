"""G2, Chapter 5, fig:afg-map. An affine map moves a triangle and a grid.

The affine map f(x, y) = (1, 1) + x (2, 1) + y (1, 3) sends P0 = (0, 0), P1 = (1, 0), P2 = (0, 1) to Q0 = (1, 1),
Q1 = (3, 2), Q2 = (2, 4). The grid of the unit square goes to a grid of parallelograms. The program checks the images
of the three vertices and that f keeps the midpoint of P1 and P2.
"""

import numpy as np

from mhb.figlib import FULL, figure

T0, M = np.array([1.0, 1.0]), np.array([[2.0, 1.0], [1.0, 3.0]])


def f(p):
    return T0 + M @ np.asarray(p, float)


P = [np.array(v, float) for v in ((0, 0), (1, 0), (0, 1))]
Q = [f(p) for p in P]
assert np.allclose(Q, [(1, 1), (3, 2), (2, 4)])
assert np.allclose(f((P[1] + P[2]) / 2), (Q[1] + Q[2]) / 2)

ALT = ("Two panels at the same scale. Left: the unit square with a grid of small squares and the triangle with "
       "vertices P0, P1, P2. Right: its image, a parallelogram with a grid of small parallelograms and the triangle "
       "with vertices Q0, Q1, Q2.")

S = [i / 4 for i in range(5)]


@figure("g2-afg-map", size=(FULL, 2.4), panels=2, ratios=(1, 2), alt=ALT)
def amap(a, b):
    for c, g in ((a, lambda p: np.asarray(p, float)), (b, f)):
        for s in S:
            c.segment(g((s, 0)), g((s, 1)), color="muted", width=0.4)
            c.segment(g((0, s)), g((1, s)), color="muted", width=0.4)
        tri = [g(p) for p in P]
        c.region(tri, color="accent", k=0.8)
        c.polygon(tri, width=1.0)
    for p, n, pos in zip(P, "012", ("below left", "below right", "above left")):
        a.point(p, f"P_{n}", pos=pos)
    for q, n, pos in zip(Q, "012", ("below left", "right", "above left")):
        b.point(q, f"Q_{n}", pos=pos)
