"""C17, Chapter 3, fig:cvsd-sum-fails. Two convex sets that touch, where the sum rule fails.

A = {t >= s^2} and B = {t <= 0} meet only at 0. N_A(0) is the ray down the vertical axis and N_B(0) the ray up it,
so N_A(0) + N_B(0) is the vertical axis, and the normal vector (1, 0) of A cap B = {0} is not in it. The program
tests the normal cones on a grid of points of A and B.
"""

import numpy as np

from mhb.figlib import FULL, figure

S = np.linspace(-3, 3, 601)
PTS_A = [(s, s * s + h) for s in S for h in (0.0, 0.5, 4.0)]
PTS_B = [(s, -h) for s in S for h in (0.0, 0.5, 4.0)]
assert all(0 * s + (-1) * t <= 0 for s, t in PTS_A)              # (0, -1) is normal to A at 0
assert all(0 * s + 1 * t <= 0 for s, t in PTS_B)                 # (0, 1) is normal to B at 0
assert any(1 * s + 0 * t > 0 for s, t in PTS_A)                  # (1, 0) is not normal to A at 0
assert any(-0.1 * s - t > 0 for s, t in PTS_A)                   # a tilted vector (a, b) with a != 0 fails too
R = 1.45                                                        # the drawn edge of A ends at height R^2

ALT = ("A parabola opening upward with its inside shaded, and the shaded half-plane below the horizontal axis. They "
       "touch only at the origin. A vertical arrow points down from the origin and another points up. A dashed "
       "horizontal arrow points right from the origin.")


@figure("c17-cvsd-sum-fails", size=(FULL, 2.3), alt=ALT)
def sum_fails(c):
    c.view(-2.2, 2.4, -1.35, 2.35)
    top = R * R
    edge = [(s, s * s) for s in np.linspace(-R, R, 121)]
    c.region(edge + [(R, top), (-R, top)], color="accent")
    c.region([(-2.1, 0), (2.1, 0), (2.1, -1.2), (-2.1, -1.2)], color="muted")
    c.curve(edge, color="accent")
    c.segment((-2.1, 0), (2.1, 0), color="muted", width=0.5)
    c.arrow((0, 0), (0, -0.95), label=r"N_A(0)", pos="right")
    c.arrow((0, 0), (0, 1.25), label=r"N_B(0)", pos="right")
    c.arrow((0, 0), (1.0, 0), color="accent", dash="dashed", width=1.0, label=r"(1, 0)", pos="above right")
    c.point((0, 0), r=1.6)
    c.label((-0.75, 1.55), "A", pos="center", color="accent")
    c.label((-1.5, -0.6), "B", pos="center")
