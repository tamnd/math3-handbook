"""N2, Chapter 11, fig:cov-shear.

A shear keeps area. (a) The rectangle [0, 2] x [0, 1.5] cut into six horizontal slices. (b) Its image under
(x, y) -> (x + 0.8 y, y), a parallelogram; each slice slides along itself by 0.8 y and keeps its length.

The method: the program maps the corners of each slice and checks by the shoelace formula that each slice keeps its
area, and that the parallelogram has the area 3 of the rectangle; the determinant of the shear is 1.
"""

import numpy as np

from mhb.figlib import FULL, figure

K = 0.8
W, H, N = 2.0, 1.5, 6
YS = np.linspace(0, H, N + 1)


def shear(p):
    return (p[0] + K * p[1], p[1])


def shoelace(pts):
    p = np.asarray(pts, float)
    return 0.5 * abs(np.dot(p[:, 0], np.roll(p[:, 1], -1)) - np.dot(p[:, 1], np.roll(p[:, 0], -1)))


def slab(y0, y1):
    return [(0, y0), (W, y0), (W, y1), (0, y1)]


assert abs(np.linalg.det(np.array([[1, K], [0, 1]])) - 1) < 1e-12
for i in range(N):
    s = slab(YS[i], YS[i + 1])
    assert abs(shoelace([shear(p) for p in s]) - shoelace(s)) < 1e-12
assert abs(shoelace([shear(p) for p in slab(0, H)]) - W * H) < 1e-12
ALT = ("Two panels at the same scale. Left: a rectangle of width 2 and height 1.5, cut by horizontal lines into six "
       "thin slices, shaded in two alternating tints. Right: its image under the shear, a parallelogram that leans "
       "to the right; each slice has moved to the right by an amount that grows with its height, and keeps its "
       "length 2.")


@figure("n2-shear", size=(FULL, 2.0), panels=2, alt=ALT)
def shear_fig(a, b):
    for c, f, cap in ((a, lambda p: p, "a rectangle"), (b, shear, r"its image under the shear")):
        c.axes(0, 3.4, 0, 1.7, xticks=(1, 2, 3), yticks=(1,))
        for i in range(N):
            c.region([f(p) for p in slab(YS[i], YS[i + 1])], k=0.55 if i % 2 else 0.8, edge="accent", width=0.5)
        c.caption = cap
    b.arrow((0, 1.5), (K * 1.5, 1.5), color="muted", width=0.6, label="0.8y", pos="above")
