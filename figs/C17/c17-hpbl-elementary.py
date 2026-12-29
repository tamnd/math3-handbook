"""C17, Chapter 10, fig:hpbl-elementary. The plane x1 + x2 + x3 = 1 and the cones of e_1, e_2, e_3.

Coordinates in the plane: u = (x - c) . (1, -1, 0)/sqrt 2 and v = (x - c) . (1, 1, -2)/sqrt 6 with
c = (1/3, 1/3, 1/3). The cone of e_3 = x1 x2 x3 meets the plane in the triangle of the three unit vectors. On the
plane e_2 = (1 - |x|^2)/2, so the cone of e_2 meets it in the disc |x - c|^2 <= 2/3, through the corners. The
cone of e_1 is the half-space x1 + x2 + x3 >= 0, which contains the whole plane (light background).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

C = np.array([1, 1, 1]) / 3
B1 = np.array([1, -1, 0]) / math.sqrt(2)
B2 = np.array([1, 1, -2]) / math.sqrt(6)


def uv(x):
    d = np.asarray(x, dtype=float) - C
    return (float(d @ B1), float(d @ B2))


CORNERS = [uv(v) for v in np.eye(3)]
R = math.sqrt(2 / 3)
for u, v in CORNERS:
    assert abs(math.hypot(u, v) - R) < 1e-12
for t in np.linspace(0, 2 * math.pi, 13):
    x = C + R * (math.cos(t) * B1 + math.sin(t) * B2)
    e2 = x[0] * x[1] + x[1] * x[2] + x[2] * x[0]
    assert abs(x.sum() - 1) < 1e-12 and abs(e2) < 1e-12

ALT = ("A shaded plane with a disc on it and a triangle inside the disc. The three corners of the triangle, the "
       "unit points (1,0,0), (0,1,0) and (0,0,1), lie on the circle. The triangle is the cone of e3, the disc the "
       "cone of e2, and the whole plane lies in the half-space of e1.")


@figure("c17-hpbl-elementary", size=(FULL, 2.6), alt=ALT)
def elementary(a):
    a.view(-1.9, 1.9, -1.0, 1.0)
    a.region([(-1.85, -0.98), (1.85, -0.98), (1.85, 0.98), (-1.85, 0.98)], color="accent", k=0.94)
    a.circle((0, 0), R, color="accent", width=1.0)
    a.region([(R * math.cos(t), R * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)[:-1]],
             color="accent", k=0.85)
    a.region(CORNERS, color="accent", k=0.65, edge="accent", width=1.2)
    a.point(CORNERS[0], "(1,0,0)", pos="right")
    a.point(CORNERS[1], "(0,1,0)", pos="left")
    a.point(CORNERS[2], "(0,0,1)", pos="below")
    a.label((0, 0.05), "\\Lambda_+(e_3)", pos="center")
    a.label((0, 0.62), "\\Lambda_+(e_2)", pos="center")
    a.label((-1.45, 0.75), "\\Lambda_+(e_1)", pos="center")
