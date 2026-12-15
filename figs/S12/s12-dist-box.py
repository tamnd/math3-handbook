"""S12, Chapter 10, fig:dist-box. A box with the edges a, b and c. The diagonal of the floor, from A to E, and the
space diagonal, from A to G, with the right angle at E between the floor diagonal and the vertical edge EG.

Method: the box of the kit with the edges a = 4, b = 3, c = 2.4; A is the corner (a, 0, 0) at the front, E the
corner (0, b, 0) at the back of the floor and G the corner (0, b, c) above it. The asserts check
AG^2 = a^2 + b^2 + c^2.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_dist import box, dist2  # noqa: E402

from mhb.figlib import figure  # noqa: E402

a, b, h = 4.0, 3.0, 2.4
A, E, G = (a, 0, 0), (0, b, 0), (0, b, h)
assert abs(dist2(A, G) - (a * a + b * b + h * h)) < 1e-9


@figure("s12-dist-box", size=(2.6, 2.0), alt="A box drawn in space. Its edges along the floor are a and b, and its height is c. A dashed diagonal of the floor goes from the front corner A to the back corner E. A thick space diagonal goes from A up to the corner G above E. The vertical edge EG meets the floor diagonal at a right angle.")
def box_fig(c):
    Q = box(c, a, b, h)
    c.segment(Q(A), Q(E), color="muted", width=1.0, dash="dashed")
    c.segment(Q(A), Q(G), color="accent", width=1.6)
    c.segment(Q(E), Q(G), color="ink", width=1.0)
    c.right_angle(Q(E), Q(A), Q(G), s=5)
    c.point(Q(A), "A", pos="below", r=1.8)
    c.point(Q(E), "E", pos="left", r=1.8)
    c.point(Q(G), "G", pos="above right", r=1.8)
    c.label((Q((0, 0, 0)) + Q((a, 0, 0))) / 2, "a", pos="below left")
    c.label((Q((a, 0, 0)) + Q((a, b, 0))) / 2, "b", pos="below right")
    c.label((Q((0, 0, 0)) + Q((0, 0, h))) / 2, "c", pos="left")
