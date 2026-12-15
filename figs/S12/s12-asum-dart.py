"""S12, Chapter 2, fig:asum-dart. A dart ABCD: a quadrilateral with the corner C pointing inward. The angles are 40
degrees at A, 45 at B, 230 at C (a reflex angle) and 45 at D. The diagonal AC lies inside and cuts it into two
triangles, ABC and ACD, with the angles 20, 45, 115 each.

Method: A = (0, 0) and the dart is symmetric about the x axis. B is on the ray from A at 20 degrees, at the
distance that makes the angle ABC 45 degrees with C = (1.2, 0). The code checks all the angles and the sum 360.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_asum import LIGHT, angle_at, direction, kid, mark, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, C = np.array((0.0, 0.0)), np.array((1.2, 0.0))
AB = 1.2 * math.sin(math.radians(115)) / math.sin(math.radians(45))
B = polar(A, AB, 20)
D = np.array((B[0], -B[1]))
assert abs(angle_at(B, A, C) - 45) < 1e-9 and abs(angle_at(C, A, B) - 115) < 1e-9
assert abs(angle_at(A, B, D) - 40) < 1e-9
inner = 360 - angle_at(C, B, A) - angle_at(C, D, A)
assert abs(inner - 130) < 1e-9 and abs(40 + 45 + (360 - inner) + 45 - 360) < 1e-9


@figure("s12-asum-dart", size=(WIDE, 1.8), alt="A dart shaped quadrilateral ABCD pointing left, with the corner C pointing inward. Its angles are 40 degrees at A, 45 degrees at B and at D, and 230 degrees at C. The dashed diagonal AC lies inside the dart.")
def asum_dart(c):
    kid(c)
    c.polygon([A, B, C, D], color="ink", width=1.3, fill=LIGHT)
    c.segment(A, C, color="accent", width=1.0, dash="dashed")
    mark(c, A, direction(A, D), direction(A, B), r=22, color="ink")
    c.label(polar(A, 0.5, 9), r"40^\circ", pos="center")
    mark(c, B, direction(B, A), direction(B, C), r=16, color="ink")
    c.label(polar(B, 0.36, 225), r"45^\circ", pos="center")
    mark(c, D, direction(D, C), direction(D, A), r=16, color="ink")
    c.label(polar(D, 0.36, 135), r"45^\circ", pos="center")
    mark(c, C, direction(C, B), direction(C, D), r=10, color="accent")
    c.label(polar(C, 0.3, 150), r"230^\circ", pos="center", color="accent")
    c.point(A, "A", pos="left")
    c.point(B, "B", pos="above right")
    c.point(C, "C", pos="right")
    c.point(D, "D", pos="below right")
