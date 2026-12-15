"""S12, milestone check, fig:s12-mile-parallels. Two parallel lines l and m, cut by a line at A and at B. The angle
at A between the crossing line and l is 65 degrees; a is the angle vertically opposite to it, b the corresponding
angle at B, and c the angle next to b on the line m.

Method: the crossing line has the direction of 65 degrees, so the angles are computed from the directions of the
lines; the code checks that a = 65, b = 65 and c = 180 - 65 = 115, and that the meeting points are on the lines.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mile import meet  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.geom import angle_between  # noqa: E402

ANG = 65.0
U = np.array([math.cos(math.radians(ANG)), math.sin(math.radians(ANG))])
A = meet((0.0, 2.0), (1.0, 0.0), (1.0, 0.0), U)
B = meet((0.0, 0.0), (1.0, 0.0), (1.0, 0.0), U)
assert abs(A[1] - 2.0) < 1e-9 and abs(B[1]) < 1e-9
right, left, up, down = np.array([1.0, 0.0]), np.array([-1.0, 0.0]), U, -U
assert abs(angle_between(right, up) - ANG) < 1e-9            # the given angle at A
assert abs(angle_between(left, down) - ANG) < 1e-9           # a: vertically opposite
assert abs(angle_between(right, up) - ANG) < 1e-9            # b: the same position at B
assert abs(angle_between(left, up) - (180 - ANG)) < 1e-9     # c: next to b on m


@figure("s12-mile-parallels", size=(WIDE * 0.6, 2.2), alt="Two horizontal parallel lines l and m, crossed by a slanted line at A on l and B on m. The angle at A to the right of the crossing line and above l is 65 degrees. The angles a at A, b and c at B are marked.")
def mile_parallels(c):
    x0, x1 = -1.6, 3.6
    c.segment((x0, 2.0), (x1, 2.0), color="ink")
    c.segment((x0, 0.0), (x1, 0.0), color="ink")
    lo, hi = B - 0.9 * U, A + 0.9 * U
    c.segment(lo, hi, color="ink")
    c.label((x1, 2.0), r"\ell", pos="right")
    c.label((x1, 0.0), "m", pos="right")
    for y in (2.0, 0.0):
        c.arrow((2.6, y), (2.8, y), color="ink")
    c.point(A, "A", pos="above left")
    c.point(B, "B", pos="below right")
    c.angle(A, A + right, A + up, label=r"65^\circ", r=16)
    c.angle(A, A + left, A + down, label="a", r=14)
    c.angle(B, B + right, B + up, label="b", r=14)
    c.angle(B, B + up, B + left, label="c", r=12)
