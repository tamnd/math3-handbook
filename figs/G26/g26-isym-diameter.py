"""G26, Chapter 8, fig:isym-diameter. The triangle T with side 1, its reflection -T and the hexagon (T - T)/2.

T has its centroid at 0. The program builds (T - T)/2 as the convex hull of the points (a - b)/2 for corners a, b
of T, and checks that it is the regular hexagon with side 1/2 and area 3 sqrt 3 / 8, that it lies in the disc of
radius 1/2, and that T does not: its circumradius is 1/sqrt 3.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def area(p):
    return 0.5 * sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))


R3 = 1 / math.sqrt(3)
T = [(R3 * math.cos(math.pi / 2 + 2 * math.pi * k / 3), R3 * math.sin(math.pi / 2 + 2 * math.pi * k / 3))
     for k in range(3)]
MT = [(-x, -y) for x, y in T]
D = [((a[0] - b[0]) / 2, (a[1] - b[1]) / 2) for a in T for b in T if a != b]
H = sorted(D, key=lambda p: math.atan2(p[1], p[0]))
assert len(H) == 6
assert np.allclose([math.dist(H[i], H[(i + 1) % 6]) for i in range(6)], 0.5)
assert np.allclose([math.hypot(*p) for p in H], 0.5)
assert np.isclose(area(H), 3 * math.sqrt(3) / 8) and np.isclose(area(T), math.sqrt(3) / 4)
assert np.allclose([math.dist(T[i], T[(i + 1) % 3]) for i in range(3)], 1.0)
assert area(H) >= area(T)
DISC = [(0.5 * math.cos(2 * math.pi * k / 180), 0.5 * math.sin(2 * math.pi * k / 180)) for k in range(180)]

ALT = ("An equilateral triangle T with one corner at the top and its reflection minus T with one corner at the "
       "bottom, drawn dashed; together they form a six-pointed star. The shaded regular hexagon about the centre is "
       "half of T minus T; its corners lie outside both triangles. A dashed circle of radius 1/2 passes through the "
       "corners of the hexagon; the corners of the triangles stick out of it.")


@figure("g26-isym-diameter", size=(WIDE * 0.8, 2.2), alt=ALT)
def diameter(a):
    a.view(-0.75, 0.75, -0.7, 0.72)
    a.region(H, color="accent", k=0.45, edge="ink")
    a.polygon(DISC, color="ink", dash="dashed", width=0.5)
    a.polygon(T, color="ink", width=0.9)
    a.polygon(MT, color="muted", dash="dashed", width=0.7)
    a.label(T[0], "T", pos="right", size="footnotesize")
    a.label(MT[0], "-T", pos="right", size="footnotesize")
    a.label((0.0, 0.0), r"\tfrac12 (T - T)", pos="center", size="footnotesize")
