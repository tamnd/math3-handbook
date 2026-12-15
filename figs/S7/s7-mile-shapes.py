"""S7, back matter, fig:s7-mile-shapes. Questions 5 and 6 of the milestone check: an L shape with square corners.
The bottom is 10 cm, the left side 7 cm, the top 6 cm and the lower right side 4 cm. The step is 4 cm across and
3 cm high. Perimeter 34 cm, area 6 x 7 + 4 x 4 = 58 square centimetres.

Method: the corners come from the four given lengths; asserts check the perimeter and the area (shoelace).
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_mile import LIGHT, dim, kid, shoelace  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

BOTTOM, LEFT, TOP, RIGHT = 10, 7, 6, 4
L = [(0, 0), (BOTTOM, 0), (BOTTOM, RIGHT), (TOP, RIGHT), (TOP, LEFT), (0, LEFT)]
assert sum(math.dist(p, q) for p, q in zip(L, L[1:] + L[:1])) == 34
assert shoelace(L) == TOP * LEFT + (BOTTOM - TOP) * RIGHT == 58


@figure("s7-mile-shapes", size=(WIDE, 1.6), alt="An L shape with square corners. The bottom is 10 cm, the left side is 7 cm, the top is 6 cm and the lower right side is 4 cm.")
def mile_shapes(c):
    kid(c)
    c.polygon(L, fill=LIGHT, width=0.9)
    dim(c, L[0], L[1], "10 cm", "below")
    dim(c, L[5], L[0], "7 cm", "left")
    dim(c, L[4], L[5], "6 cm", "above")
    dim(c, L[1], L[2], "4 cm", "right")
