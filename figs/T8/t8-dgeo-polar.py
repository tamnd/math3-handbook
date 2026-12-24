"""T8, Chapter 1, fig:dgeo-polar. An ellipse and a lattice, with the polar ellipse and the dual lattice.

K is x^2/4 + y^2 <= 1 and the lattice is Z(2, -1) + Z(3, 1). The dual lattice has the basis (1, 2)/5, (1, -3)/5. The
program checks the scalar products and, on all points in a large box, that these vectors attain the minima of K*.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure

V1, V2 = (2, -1), (3, 1)
W1, W2 = (F(1, 5), F(2, 5)), (F(1, 5), F(-3, 5))


def dot(p, q):
    return p[0] * q[0] + p[1] * q[1]


assert dot(V1, W1) == 0 and abs(dot(V1, W2)) == 1 and abs(dot(V2, W1)) == 1 and dot(V2, W2) == 0


def span(p, q):
    return [(a * p[0] + b * q[0], a * p[1] + b * q[1]) for a in range(-9, 10) for b in range(-9, 10)]


LAT, DUAL = span(V1, V2), span(W1, W2)
ORD = sorted((4 * x * x + y * y, (x, y)) for x, y in DUAL if (x, y) != (0, 0))
assert W1 in (ORD[0][1], ORD[1][1]) and W2 in (ORD[2][1], ORD[3][1])
assert ORD[0][0] == F(8, 25) and ORD[2][0] == F(13, 25)
assert 1 <= 2 * ORD[2][0] and 1 <= F(13, 4) * ORD[0][0]


def ell(a, b):
    return [(a * math.cos(s * math.pi / 90), b * math.sin(s * math.pi / 90)) for s in range(181)]


ALT = ("Two panels. Left: a wide shaded ellipse K, lattice points, and arrows from 0 to v1 = (2, -1) and v2 = (3, 1). "
       "Right: a tall shaded ellipse, the points of the dual lattice, and arrows to w1 = (1/5, 2/5), which is at a "
       "right angle to v1, and to w2 = (1/5, -3/5), which is at a right angle to v2.")


@figure("t8-dgeo-polar", size=(FULL, 2.55), panels=2, share=False, alt=ALT)
def plot(a, b):
    for c, body, pts, x, y, s in ((a, ell(2, 1), LAT, 3.9, 3.4, 1), (b, ell(0.5, 1), DUAL, 1.3, 1.13, 1)):
        c.view(-x, x, -y, y)
        c.region(body, color="accent", edge="accent", width=1.0)
        for p in pts:
            if abs(p[0]) <= x and abs(p[1]) <= y:
                c.point((float(p[0]), float(p[1])), color="ink", r=1.6)
    for c, p, t, w in ((a, V1, "v_1", "below right"), (a, V2, "v_2", "above"), (b, W1, "w_1", "above"),
                       (b, W2, "w_2", "left")):
        q = (float(p[0]), float(p[1]))
        c.arrow((0, 0), q, color="ink", width=0.9)
        c.label(q, t, pos=w, gap=3)
    a.label((-1.0, 0.35), "K", pos="center")
    b.label((0.03, 0.74), "K^*", pos="center")
