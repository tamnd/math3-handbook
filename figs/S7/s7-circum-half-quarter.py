"""S7, Chapter 8, fig:circum-half-quarter. Parts of a circle. (a) A semicircle with a diameter of 10 cm: its curved
edge is half of 31.4 cm, which is 15.7 cm, and the way all round it is 15.7 + 10 = 25.7 cm. (b) A quarter circle with
a radius of 4 cm: its curved edge is a quarter of 3.14 x 8 = 25.12 cm, which is 6.28 cm, and the way all round it
is 6.28 + 4 + 4 = 14.28 cm.

Method: drawing units are centimetres. The asserts check the drawn arcs (as many short segments) against pi d / 2
and pi d / 4, and the labels against 3.14.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import LIGHT, PI, circ, kid, length  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

D = 10.0
HALF = circ((0, 0), D / 2, 0, 180, n=240)
R = 4.0
QUART = circ((0, 0), R, 0, 90, n=240)
assert abs(length(HALF) - math.pi * D / 2) < 1e-3 and abs(length(QUART) - math.pi * 2 * R / 4) < 1e-3
assert abs(PI * D / 2 - 15.7) < 1e-9 and abs(PI * D / 2 + D - 25.7) < 1e-9
assert abs(PI * 2 * R / 4 - 6.28) < 1e-9 and abs(PI * 2 * R / 4 + 2 * R - 14.28) < 1e-9


@figure("s7-circum-half-quarter", size=(FULL, 1.8), panels=2, ratios=(12, 6.5), share=True, alt="(a) A semicircle on a diameter of 10 cm; its curved edge is 15.7 cm. (b) A quarter circle with two radii of 4 cm; its curved edge is 6.28 cm.")
def circum_half_quarter(a, b):
    kid(a)
    kid(b)
    a.polygon(HALF, fill=LIGHT, color=None)
    a.path(HALF, color="accent", width=1.6)
    a.segment((-D / 2, 0), (D / 2, 0), color="ink", width=1.0)
    a.point((0, 0))
    a.text((0, -0.1), "10 cm", pos="below")
    a.text((D / 2 * math.cos(math.radians(50)) + 0.2, D / 2 * math.sin(math.radians(50)) + 0.2), "15.7 cm", pos="above right")
    a.caption = "a semicircle"
    b.polygon([(0, 0)] + QUART, fill=LIGHT, color=None)
    b.path(QUART, color="accent", width=1.6)
    b.segment((0, 0), (R, 0), color="ink", width=1.0)
    b.segment((0, 0), (0, R), color="ink", width=1.0)
    b.right_angle((0, 0), (1, 0), (0, 1), s=6)
    b.text((R / 2, -0.1), "4 cm", pos="below")
    b.text((-0.1, R / 2), "4 cm", pos="left")
    b.text((R * math.cos(math.radians(45)) + 0.15, R * math.sin(math.radians(45)) + 0.15), "6.28 cm", pos="above right")
    b.caption = "a quarter circle"
