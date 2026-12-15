"""N2, Chapter 5, fig:chain-mvt-failure.

The annulus 1 < r < 2 slit along the positive x-axis, with the polar angle theta in (0, 2 pi) on it. The points
a = (1.5, 0.05) and b = (1.5, -0.05) lie on the two sides of the slit. The segment from a to b crosses the slit, so
it leaves the set; a path inside the set goes around the hole.

The method: the program computes theta(b) - theta(a), which is about 6.2165, and checks that |grad theta| = 1/r
is below 1 on the annulus, so the mean value inequality with the constant 1 would give at most |b - a| = 0.1.
"""

import math

import numpy as np

from mhb.figlib import figure

A, B = np.array([1.5, 0.05]), np.array([1.5, -0.05])


def theta(p):
    t = math.atan2(p[1], p[0])
    return t if t > 0 else t + 2 * math.pi


JUMP = theta(B) - theta(A)
assert abs(JUMP - 6.2165) < 1e-3
assert abs(np.linalg.norm(B - A) - 0.1) < 1e-12
for r in np.linspace(1.001, 1.999, 50):
    assert 1 / r < 1
ALT = ("A shaded ring between the circles of radius 1 and 2, cut along the positive x-axis by a slit. Two points a "
       "and b sit just above and just below the slit. A short dashed segment joins them across the slit. A curved "
       "arrow goes from a around the hole, counterclockwise, to b, inside the ring.")


@figure("n2-mvt-failure", size=(2.8, 2.6), alt=ALT)
def mvt_failure(c):
    c.view(-2.3, 2.5, -2.3, 2.3)
    s = np.linspace(0.02, 2 * math.pi - 0.02, 180)
    ring = [(2 * math.cos(u), 2 * math.sin(u)) for u in s] + [(math.cos(u), math.sin(u)) for u in s[::-1]]
    c.region(ring)
    c.circle((0, 0), 2, color="accent", width=0.8, dash="dashed")
    c.circle((0, 0), 1, color="accent", width=0.8, dash="dashed")
    c.segment((1, 0), (2, 0), color="ink", width=1.2)
    c.label((2, 0), r"\text{slit}", pos="right", size="footnotesize")
    c.segment(A, B, color="muted", width=0.8, dash="dashed")
    c.point(A, r"\mathbf{a}", pos="above left", r=1.2)
    c.point(B, r"\mathbf{b}", pos="below left", r=1.2)
    u = np.linspace(0.12, 2 * math.pi - 0.12, 120)
    c.path([(1.5 * math.cos(t), 1.5 * math.sin(t)) for t in u], color="ink", width=0.7, arrow="->")
    c.label((-1.5, 0), r"\theta \approx \pi", pos="right", size="footnotesize")
