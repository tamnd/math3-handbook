"""S7, Chapter 9, fig:disc-practice-parts, for the exercises. (a) A rectangle 10 cm by 6 cm with a half circle of
diameter 6 cm on its right side: 60 + 14.13 = 74.13. (b) A square of 8 cm with a round hole of radius 2 cm: 64 - 12.56
= 51.44. (c) A rectangle 10 cm by 8 cm with a half circle of diameter 10 cm cut from its top: 80 - 39.25 = 40.75.
All in square centimetres, with 3.14.

Method: drawn to the same scale. The asserts check the answers, and compare the polygon areas with pi within a small
error.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_disc import LIGHT, circ, close, kid, polar, shoelace  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402


def arc(o, r, a0, a1, n=48):
    return [polar(o, r, a0 + (a1 - a0) * k / n) for k in range(n + 1)]


A = [(0, 0)] + arc((10, 3), 3, -90, 90) + [(0, 6)]
C = [(0, 0), (10, 0), (10, 8)] + arc((5, 8), 5, 0, -180) + [(0, 8)]
assert close(60 + circ(3) / 2, 74.13) and close(64 - circ(2), 51.44) and close(80 - circ(5) / 2, 40.75)
assert abs(shoelace(A) - (60 + math.pi * 4.5)) < 0.05 and abs(shoelace(C) - (80 - math.pi * 12.5)) < 0.1


@figure("s7-disc-practice-parts", size=(FULL, 1.3), panels=3, ratios=(13, 8, 10), share=True, alt="Three shapes. (a) A rectangle 10 cm long and 6 cm high with a half circle on its right side. (b) A square of 8 cm with a round hole of radius 2 cm in the middle. (c) A rectangle 10 cm long and 8 cm high with a half circle of diameter 10 cm cut out of its top side.")
def disc_practice_parts(a, b, c):
    for k in (a, b, c):
        kid(k)
    a.polygon(A, fill=LIGHT, width=0.9)
    a.segment((10, 0), (10, 6), width=0.5, dash="dashed")
    a.text((5, 0), "10 cm", pos="below")
    a.text((0, 3), "6 cm", pos="left")
    b.polygon([(0, 0), (8, 0), (8, 8), (0, 8)], fill=LIGHT, width=0.9)
    b.circle((4, 4), 2, fill="white", width=0.9)
    b.segment((4, 4), (6, 4), width=0.8)
    b.text((4, 8), "the hole: radius 2 cm", pos="above", size="small")
    b.text((4, 0), "8 cm", pos="below")
    c.polygon(C, fill=LIGHT, width=0.9)
    c.text((5, 0), "10 cm", pos="below")
    c.text((10, 4), "8 cm", pos="right")
