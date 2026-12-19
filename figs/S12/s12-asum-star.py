"""S12, Chapter 2, fig:asum-star. The proof for the star. The line EB crosses AD at X and AC at Y. The angle AXY is
an exterior angle of the triangle DXB, so it is x = b + d; the angle AYX is an exterior angle of the triangle CYE, so
it is y = c + e; the triangle AXY then gives a + b + c + d + e = 180 degrees.

Method: the star of fig:asum-opening, with the same tips. X and Y are computed as crossing points. The code checks
that X lies between A and D and between E and B, that Y lies between A and C and between X and B, and the two
exterior angles AXY = b + d and AYX = c + e.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_asum import LIGHT, angle_at, direction, kid, mark, meet, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TH = [102.5, 171.6, 240.8, 314.8, 27.0]
R = [0.941, 0.996, 0.962, 0.943, 1.017]
A, B, C, D, E = (polar((0.0, 0.0), r, t) for r, t in zip(R, TH))
X, Y = meet(A, D, E, B), meet(A, C, E, B)
a, b, c_, d, e = angle_at(A, C, D), angle_at(B, D, E), angle_at(C, E, A), angle_at(D, A, B), angle_at(E, B, C)


def inside(p, q, r):
    """True when r lies strictly between p and q on the segment pq."""
    t = float((r - p) @ (q - p)) / float((q - p) @ (q - p))
    return 0 < t < 1 and np.linalg.norm(p + t * (q - p) - r) < 1e-9


assert inside(A, D, X) and inside(E, B, X) and inside(A, C, Y) and inside(X, B, Y)
assert abs(angle_at(X, A, Y) - (b + d)) < 1e-9 and abs(angle_at(Y, A, X) - (c_ + e)) < 1e-9
assert abs(a + b + c_ + d + e - 180) < 1e-9


def tip(c, v, p, q, label, r=15, color="accent"):
    d1, d2 = direction(v, p), direction(v, q)
    if (d2 - d1) % 360 > 180:
        d1, d2 = d2, d1
    mark(c, v, d1, d2, label=label, r=r, color=color)


@figure("s12-asum-star", size=(WIDE, 2.6), alt="The star with tips A, B, C, D and E. The line EB crosses AD at X and AC at Y. The small triangle AXY at the top is shaded. Its angle at X is marked x and its angle at Y is marked y. The tips a, b, c, d and e are marked.")
def asum_star(c):
    kid(c)
    c.path([A, X, Y], color=None, closed=True, fill=LIGHT)
    c.path([A, C, E, B, D], color="ink", width=1.3, closed=True)
    tip(c, A, C, D, "a", r=20)
    tip(c, B, D, E, "b", r=20)
    tip(c, C, E, A, "c", r=20)
    tip(c, D, A, B, "d", r=20)
    tip(c, E, B, C, "e", r=20)
    tip(c, X, A, Y, "x", r=8, color="ink")
    tip(c, Y, A, X, "y", r=8, color="ink")
    for k, v in zip("ABCDE", (A, B, C, D, E)):
        c.point(v, k, pos=direction((0, 0), v))
    c.point(X, "X", pos=math.degrees(math.atan2(*(X - Y)[::-1])) + 20)
    c.point(Y, "Y", pos=math.degrees(math.atan2(*(Y - X)[::-1])) - 35)
