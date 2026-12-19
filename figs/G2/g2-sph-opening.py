"""G2, Chapter 7, fig:sph-opening. A triangle on the sphere with three right angles.

The corners are the points A = (1, 0, 0), B = (0, 1, 0) and C = (0, 0, 1) where the axes meet the unit sphere. Each
side is a quarter of a great circle, and the three angles are right angles, so the angle sum is 3 pi / 2. The
program checks the angles from the vertices.
"""

import math

import numpy as np

from mhb.figlib import figure
from sphkit import View, circle, slerp

A, B, C = np.array([1.0, 0, 0]), np.array([0, 1.0, 0]), np.array([0, 0, 1.0])
V = View(24, 40)

ALT = ("A sphere seen from above the first octant. A triangle with corners on the three axes is shaded; its three "
       "sides are quarter arcs of great circles, the equator and two meridians, and each of its three angles is "
       "marked as a right angle.")


@figure("g2-sph-opening", size=(2.6, 2.4), alt=ALT)
def opening(c):
    V.outline(c)
    for n in (C, A, B):
        V.curve(c, circle(n), color="muted", width=0.5)
    side = slerp(A, B) + slerp(B, C)[1:] + slerp(C, A)[1:]
    V.region(c, side)
    V.curve(c, side, color="accent", width=1.3, back=False)
    for v, a, b in ((A, B, C), (B, C, A), (C, A, B)):
        th = V.angle(c, v, a, b, r=0.17)
        assert abs(th - math.pi / 2) < 1e-12
    V.point(c, A, "A", pos="below left")
    V.point(c, B, "B", pos="right")
    n0 = len(c.items)
    V.point(c, C, "C", pos="above")
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True  # the outline of the sphere runs behind C
