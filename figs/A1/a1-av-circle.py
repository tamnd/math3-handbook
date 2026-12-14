"""A1, Chapter 8, fig:av-circle. The direction of A v at points v of the unit circle, for A = [[4, 1], [2, 3]].

At 24 points v = (cos t, sin t), t = 15k degrees, an arrow from v to v + A v / 5. The four points on the eigenlines
through (1, 1) and (1, -2) get arrows in the accent, which lie on the radius; two of them (t = 45 and 225 degrees) are
among the 24. The method: the program asserts that A v is a multiple of v at the four points, and that the cross
product of v and A v is not zero at the other 22 points.
"""

import math

import numpy as np
from c8kit import A, V1, V2, field, unit

from mhb.figlib import figure, style

EIG = [V1, -V1, V2, -V2]
for v in EIG:
    w = A @ unit(v)
    assert abs(v[0] * w[1] - v[1] * w[0]) < 1e-12
for k in range(24):
    t = 2 * math.pi * k / 24
    v = np.array([math.cos(t), math.sin(t)])
    w = A @ v
    cross = abs(v[0] * w[1] - v[1] * w[0])
    assert (cross < 1e-12) == (k in (3, 15)) and (k in (3, 15) or cross > 0.05)
ALT = ("A circle with arrows from points on it. Most arrows lean away from the radius; on two lines through the "
       "centre the arrows point straight along the radius.")


@figure("a1-av-circle", size=(3.0, 3.0), alt=ALT)
def av_circle(c):
    c.view(-2.1, 2.1, -2.1, 2.1)
    c.line((0, 0), V1, color="accent", width=style.CTRL)
    c.line((0, 0), V2, color="accent", width=style.CTRL)
    field(c, A, n=24, s=0.2, extra=EIG)
    c.label(1.9 * unit(V1), r"(1, 1)", pos="right", color="accent", size="footnotesize")
    c.label(1.9 * unit(V2), r"(1, -2)", pos="right", color="accent", size="footnotesize")
