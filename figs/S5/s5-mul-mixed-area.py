"""S5, Chapter 9, fig:mul-mixed-area. 1 1/2 x 2 1/3 with the area model: a rectangle 2 1/3 wide and 1 1/2 tall, cut
at 2 across and at 1 up into four pieces: 1 x 2 = 2, 1 x 1/3 = 1/3, 1/2 x 2 = 1, 1/2 x 1/3 = 1/6.

Method: the four products add to 2 + 1/3 + 1 + 1/6 = 3 1/2, and the program checks that this is 3/2 x 7/3.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, fr, kid, mixed, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

WA, WB = 2, F(1, 3)
HA, HB = 1, F(1, 2)
U = 2.0
pieces = [HA * WA, HA * WB, HB * WA, HB * WB]
assert sum(pieces) == (HA + HB) * (WA + WB) == F(3, 2) * F(7, 3) == F(7, 2)


@figure("s5-mul-mixed-area", size=(WIDE, 2.4), alt="A rectangle two and one third wide and one and a half tall, cut into four pieces. The big piece is 2, the thin piece at its right is one third, the piece over the big piece is 1, and the small corner piece is one sixth.")
def mixed_area(c):
    kid(c)
    x1, x2 = WA * U, float(WA + WB) * U
    y1, y2 = HA * U, float(HA + HB) * U
    rect(c, 0, 0, x1, y1, fill=SHADE)
    rect(c, x1, 0, x2, y1, fill=LIGHT)
    rect(c, 0, y1, x1, y2, fill=LIGHT)
    rect(c, x1, y1, x2, y2, fill="white")
    c.label((x1 / 2, y1 / 2), "2", pos="center")
    c.label(((x1 + x2) / 2, y1 / 2), fr(1, 3), pos="center")
    c.label((x1 / 2, (y1 + y2) / 2), "1", pos="center")
    c.label(((x1 + x2) / 2, (y1 + y2) / 2), fr(1, 6), pos="center", size="normalsize")
    c.brace((x1, -0.1), (0, -0.1), "2")
    c.brace((x2, -0.1), (x1, -0.1), fr(1, 3))
    c.brace((-0.1, 0), (-0.1, y1), "1")
    c.brace((-0.1, y1), (-0.1, y2), fr(1, 2))
    c.label((x2 + 0.3, y2 / 2), r"\text{area} = " + mixed(F(7, 2)), pos="right")
