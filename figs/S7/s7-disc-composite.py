"""S7, Chapter 9, fig:disc-composite. Shapes made of rectangles and parts of circles. (a) A sports field: a rectangle
100 m by 60 m with a half circle of radius 30 m at each end. Area 6000 + 3.14 x 30 x 30 = 8826 square metres. (b) A
window: a rectangle 60 cm wide and 80 cm high with a half circle of radius 30 cm on top. Area 4800 + 3.14 x 30 x 30 / 2
= 6213 square centimetres. (c) A square of 8 cm with a quarter circle of radius 8 cm taken away. Area 64 - 50.24 =
13.76 square centimetres.

Method: each shape is a polygon of a rectangle and arcs. The asserts check the areas with 3.14, and compare the
polygon areas with the areas computed with pi.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_disc import LIGHT, circ, close, kid, polar, shoelace  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402


def arc(o, r, a0, a1, n=48):
    return [polar(o, r, a0 + (a1 - a0) * k / n) for k in range(n + 1)]


FIELD = arc((100, 30), 30, -90, 90) + arc((0, 30), 30, 90, 270)
WINDOW = [(0, 0), (60, 0)] + arc((30, 80), 30, 0, 180)
CORNER = [(8, 0), (8, 8), (0, 8)] + arc((0, 0), 8, 90, 0)
assert close(100 * 60 + circ(30), 8826) and close(60 * 80 + circ(30) / 2, 6213) and close(64 - circ(8) / 4, 13.76)
assert abs(shoelace(FIELD) - (6000 + math.pi * 900)) < 5
assert abs(shoelace(WINDOW) - (4800 + math.pi * 450)) < 3
assert abs(shoelace(CORNER) - (64 - math.pi * 16)) < 0.1


@figure("s7-disc-composite", size=(FULL, 1.45), panels=3, ratios=(2.2, 1, 1), share=False, alt="(a) A sports field: a rectangle 100 m long and 60 m wide with a half circle at each end. (b) A window: a rectangle 60 cm wide and 80 cm high with a half circle on top. (c) A square of 8 cm with a quarter circle cut away from one corner.")
def disc_composite(a, b, c):
    for k in (a, b, c):
        kid(k)
    a.polygon(FIELD, fill=LIGHT, width=0.9)
    a.segment((0, 0), (0, 60), width=0.5, dash="dashed")
    a.segment((100, 0), (100, 60), width=0.5, dash="dashed")
    a.text((50, 0), "100 m", pos="above")
    a.text((0, 30), "60 m", pos="right")
    a.caption = "a sports field"
    b.polygon(WINDOW, fill=LIGHT, width=0.9)
    b.segment((0, 80), (60, 80), width=0.5, dash="dashed")
    b.text((30, 0), "60 cm", pos="below")
    b.text((60, 40), "80 cm", pos="right")
    b.caption = "a window"
    c.polygon([(0, 0), (8, 0), (8, 8), (0, 8)], fill=None, width=0.5, dash="dashed")
    c.polygon(CORNER, fill=LIGHT, width=0.9)
    c.text((4, 0), "8 cm", pos="below")
    c.text((0, 4), "8 cm", pos="left")
    c.caption = "a square with a corner cut"
