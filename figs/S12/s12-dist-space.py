"""S12, Chapter 10, fig:dist-space. Three axes at right angles from the origin O, along three edges of a box. The
corner P of the box has the coordinates (2, 3, 6), and OP = 7.

Method: the box of the kit with the edges 2, 3 and 6 along the axes x, y and z, with the origin at its corner
(0, 0, 0); the axes are drawn on beyond the box. The asserts check 2^2 + 3^2 + 6^2 = 7^2.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_dist import box, dist2, proj  # noqa: E402

from mhb.figlib import figure  # noqa: E402

a, b, h = 2.0, 3.0, 6.0
P = (a, b, h)
assert dist2((0, 0, 0), P) == 49


@figure("s12-dist-space", size=(2.4, 2.8), alt="Three axes x, y and z at right angles from the origin O. A box with the edges 2 along the x-axis, 3 along the y-axis and 6 along the z-axis has one corner at O. The opposite corner P has the coordinates 2, 3 and 6. A thick segment joins O to P.")
def space(c):
    Q = box(c, a, b, h)
    O = Q((0, 0, 0))
    c.arrow(Q((a, 0, 0)), Q((a + 1.6, 0, 0)), color="ink", width=0.7)
    c.label(Q((a + 1.6, 0, 0)), "x", pos="right")
    c.arrow(Q((0, 0, h)), Q((0, 0, h + 1.2)), color="ink", width=0.7)
    c.label(Q((0, 0, h + 1.2)), "z", pos="above")
    c.arrow(Q((0, b, 0)), Q((0, b + 1.6, 0)), color="muted", width=0.6, dash="dashed")
    c.label(Q((0, b + 1.6, 0)), "y", pos="right", color="muted")
    c.segment(O, Q(P), color="accent", width=1.6)
    c.point(O, "O", pos="left", r=1.8)
    c.point(Q(P), "P(2, 3, 6)", pos="above right", color="accent", r=2.2)
    c.label((Q((0, 0, 0)) + Q((a, 0, 0))) / 2, "2", pos="below left")
    c.label((Q((a, 0, 0)) + Q((a, b, 0))) / 2, "3", pos="below right")
    c.label((Q((0, 0, 0)) + Q((0, 0, h))) / 2, "6", pos="left")
