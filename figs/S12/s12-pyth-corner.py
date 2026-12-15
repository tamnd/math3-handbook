"""S12, Chapter 9, fig:pyth-corner. The corner P of the inner shape of fig:pyth-proof (a). On the bottom side of
the big square, the angle beta of the left triangle, the corner of the inner shape, and the angle alpha of the
right triangle make a straight angle.

Method: the same a = 1.6 and b = 3 as fig:pyth-proof. alpha is the angle opposite the leg a and beta the angle
opposite the leg b. The code checks that the angle of the right triangle at P is alpha, that of the left triangle
is beta, and that alpha + beta = 90 degrees, so that the corner is 180 - 90 = 90 degrees.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_pyth import LIGHT, LINE, MID, tri  # noqa: E402

from mhb.figlib import figure  # noqa: E402

a, b = 1.6, 3.0
s = a + b
O, P, Q, R, S, E = (0.0, 0.0), (a, 0.0), (s, a), (b, s), (0.0, b), (s, 0.0)


def ang(v, x, y):
    u, w = np.subtract(x, v), np.subtract(y, v)
    return math.degrees(math.acos(u @ w / math.hypot(*u) / math.hypot(*w)))


alpha = math.degrees(math.atan2(a, b))
beta = math.degrees(math.atan2(b, a))
assert abs(ang(P, E, Q) - alpha) < 1e-9 and abs(ang(P, S, O) - beta) < 1e-9
assert abs(alpha + beta - 90) < 1e-9
assert abs(ang(P, Q, S) - 90) < 1e-9


@figure("s12-pyth-corner", size=(2.4, 2.4), alt="The first square of the proof without its two upper triangles. At the point P on the bottom side, the left triangle has the angle beta, the right triangle has the angle alpha, and between them is the corner of the inner shape, marked with a question mark.")
def corner(c):
    tri(c, [O, P, S], fill=LIGHT)
    tri(c, [E, Q, P], fill=LIGHT)
    c.polygon([P, Q, R, S], fill=MID, color="ink", width=LINE)
    c.segment((-0.3, 0), (s + 0.3, 0), color="ink", width=LINE)
    c.angle(P, E, Q, r=16, label=r"\alpha")
    c.angle(P, Q, S, r=12, label="?")
    c.angle(P, S, O, r=16, label=r"\beta")
    c.point(P, "P", pos="below", r=1.2)
