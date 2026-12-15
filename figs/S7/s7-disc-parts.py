"""S7, Chapter 9, fig:disc-parts. Parts of a circle. (a) A half circle of radius 4 cm: 3.14 x 4 x 4 / 2 = 25.12 square
centimetres. (b) A quarter circle of radius 6 cm: 3.14 x 6 x 6 / 4 = 28.26. (c) A sector that is one sixth of a
circle of radius 6 cm, with an angle of 60 degrees: 3.14 x 6 x 6 / 6 = 18.84.

Method: sector() gives each outline; the asserts check each area with 3.14, and compare the polygon areas with the
true areas (pi) within a small error.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_disc import LIGHT, circ, close, kid, polar, sector, shoelace  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

HALF = sector((0, 0), 4, 0, 180)
QUART = sector((0, 0), 6, 0, 90)
SIXTH = sector((0, 0), 6, 0, 60)
assert close(circ(4) / 2, 25.12) and close(circ(6) / 4, 28.26) and close(circ(6) / 6, 18.84)
for p, r, k in ((HALF, 4, 2), (QUART, 6, 4), (SIXTH, 6, 6)):
    assert abs(shoelace(p) - math.pi * r * r / k) < 0.05


@figure("s7-disc-parts", size=(FULL, 1.35), panels=3, ratios=(8, 6, 6), share=True, alt="(a) A half circle with a radius of 4 cm. (b) A quarter circle with a radius of 6 cm and a square corner. (c) A sector with an angle of 60 degrees and a radius of 6 cm.")
def disc_parts(a, b, c):
    for k in (a, b, c):
        kid(k)
    a.polygon(HALF, fill=LIGHT, width=0.9)
    a.point((0, 0), r=1.4)
    a.text((2, 0), "4 cm", pos="below")
    a.caption = "a half circle"
    b.polygon(QUART, fill=LIGHT, width=0.9)
    b.right_angle((0, 0), (6, 0), (0, 6), s=6)
    b.text((3, 0), "6 cm", pos="below")
    b.caption = "a quarter circle"
    c.polygon(SIXTH, fill=LIGHT, width=0.9)
    c.angle((0, 0), (6, 0), polar((0, 0), 6, 60), label="60^\\circ", r=13)
    c.text((3, 0), "6 cm", pos="below")
    c.caption = "one sixth of a circle"
