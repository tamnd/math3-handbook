"""S12, Chapter 11, fig:cyl-net. The net of a closed cylinder of radius r and height h: the curved side unrolls to a
rectangle h high and 2 pi r long, the circumference of an end, and the two ends are circles of radius r that touch
the long sides of the rectangle. An arrow inside the rectangle shows its length.

Method: plain plane geometry, drawn with r = 0.55 and h = 1.5. The circles touch the rectangle at the middle of its
top side and of its bottom side. The code checks that the length of the rectangle is the circumference of a circle.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cyl import FRONT, TOP  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

R, H = 0.55, 1.5
L = 2 * math.pi * R
assert abs(L / (2 * R) - math.pi) < 1e-12


@figure("s12-cyl-net", size=(WIDE, 2.4), alt="The net of a cylinder. A long rectangle, h high and 2 pi r long, with a circle of radius r touching the middle of its top side and another circle of radius r touching the middle of its bottom side.")
def net(c):
    c.polygon([(0, 0), (L, 0), (L, H), (0, H)], fill=FRONT)
    c.circle((L / 2, H + R), R, fill=TOP)
    c.circle((L / 2, -R), R, fill=TOP)
    c.point((L / 2, H + R), r=1.2)
    c.segment((L / 2, H + R), (L / 2 + R, H + R), width=0.6)
    c.label((L / 2 + R / 2, H + R), "r", pos="above")
    c.arrow((0, 0.22), (L, 0.22), width=0.5, both=True)
    c.label((L / 2, 0.22), r"2\pi r", pos="above")
    c.label((0, H / 2), "h", pos="left")
