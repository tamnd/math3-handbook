"""S12, Chapter 10, fig:dist-circle. The circle with the centre C(a, b) and the radius r. A point P(x, y) of the circle
makes a right triangle with the legs x - a and y - b and the hypotenuse r.

Method: C = (0, 0) on the page, r = 2, and P at the angle 35 degrees, so that both legs are positive. The asserts
check that P is on the circle.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_dist import dist2  # noqa: E402

from mhb.figlib import figure  # noqa: E402

import math  # noqa: E402

C = np.array([0.0, 0.0])
R = 2.0
P = C + R * np.array([math.cos(math.radians(35)), math.sin(math.radians(35))])
F = np.array([P[0], C[1]])
assert abs(dist2(C, P) - R * R) < 1e-9


@figure("s12-dist-circle", size=(2.2, 2.2), alt="A circle with the centre C with the coordinates a and b. A radius r goes from C to a point P with the coordinates x and y on the circle. A dashed horizontal leg from C, marked x minus a, and a dashed vertical leg up to P, marked y minus b, make a right triangle with the radius.")
def circle(c):
    c.circle(C, R, color="ink", width=1.0)
    c.segment(C, F, color="muted", width=0.9, dash="dashed")
    c.segment(F, P, color="muted", width=0.9, dash="dashed")
    c.right_angle(F, C, P, s=5)
    c.segment(C, P, color="accent", width=1.4)
    c.point(C, "C(a, b)", pos="left", r=2.0)
    c.point(P, "P(x, y)", pos="above right", color="accent", r=2.2)
    c.label((C + P) / 2, "r", pos="above left", color="accent")
    c.label((C + F) / 2, "x - a", pos="below", size="small")
    c.label((F + P) / 2, "y - b", pos="left", size="small")
