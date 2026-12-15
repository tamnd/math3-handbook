"""S12, Chapter 10, fig:dist-origin. A point P(x, y) and the origin O. The foot F(x, 0) on the x-axis makes a right
triangle with the legs x and y, so OP is the root of x^2 + y^2.

Method: P = (4, 2.6) in the first quadrant. The asserts check that the triangle OFP has its right angle at F.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_dist import dist2  # noqa: E402

from mhb.figlib import figure  # noqa: E402

O, F, P = np.array([0.0, 0.0]), np.array([4.0, 0.0]), np.array([4.0, 2.6])
assert abs(dist2(O, P) - (dist2(O, F) + dist2(F, P))) < 1e-9


@figure("s12-dist-origin", size=(2.5, 1.7), alt="Axes x and y with the origin O. The point P with the coordinates x and y is joined to O. The foot F is on the x-axis below P. The leg OF is marked x, the leg FP is marked y, and OP is marked as the square root of x squared plus y squared.")
def origin(c):
    c.path([(-0.3, 0), (5.2, 0)], color="ink", width=0.7, arrow="->")
    c.path([(0, -0.3), (0, 3.4)], color="ink", width=0.7, arrow="->")
    c.label((5.2, 0), "x", pos="below")
    c.label((0, 3.4), "y", pos="left")
    c.segment(F, P, color="muted", width=1.0, dash="dashed")
    c.right_angle(F, O, P)
    c.segment(O, P, color="accent", width=1.4)
    c.point(O, "O", pos="below left", r=1.6)
    c.point(F, "F", pos="below", r=1.6)
    c.point(P, "P(x, y)", pos="above right", color="accent", r=2.2)
    c.label((O + F) / 2, "x", pos="below")
    c.label((F + P) / 2, "y", pos="right")
    c.label((O + P) / 2, r"\sqrt{x^2 + y^2}", pos="above left", color="accent")
