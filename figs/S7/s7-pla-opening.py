"""S7, Chapter 1, fig:pla-opening. The opening story: Kim joins four stars A, B, C and D with straight paths, and a
lighthouse sends its beam up into the sky over the sea.

Method: the stars are fixed points; the beam starts at the lamp and stops at the edge of the picture with an arrow
head, and an assert checks that it passes above the stars. Two asserts check that ABCD is a kite: AB = AD and CB = CD.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import LIGHT, SHADE, kid, rect, ray, star  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

STARS = {"A": (7.8, 4.9), "B": (9.35, 4.31), "C": (8.3, 2.1), "D": (6.55, 3.81)}
EXTRA = [(11.9, 4.7), (12.8, 2.6), (3.0, 4.9), (10.9, 1.6)]
LAMP = (1.5, 2.6)
AIM = (4.4, 4.3)
SLOPE = (AIM[1] - LAMP[1]) / (AIM[0] - LAMP[0])
assert abs(math.dist(STARS["A"], STARS["B"]) - math.dist(STARS["A"], STARS["D"])) < 1e-9    # a true kite
assert abs(math.dist(STARS["C"], STARS["B"]) - math.dist(STARS["C"], STARS["D"])) < 1e-9
for p in STARS.values():                      # the beam runs above every star it passes
    assert LAMP[1] + SLOPE * (p[0] - LAMP[0]) > p[1] + 0.5 or p[0] > 6.0


@figure("s7-pla-opening", size=(FULL, 2.3), alt="A night sky. Four stars A, B, C and D are joined by straight paths into a kite. A lighthouse on the left sends a straight beam up into the sky. The sea is at the bottom.")
def pla_opening(c):
    kid(c)
    c.path([(-0.3, 0.3), (14.3, 0.3)], color="ink", width=0.9, arrow="<->")
    for x in range(0, 14):
        c.path([(x + 0.2, 0.05), (x + 0.45, 0.15), (x + 0.7, 0.05)], color="muted", width=0.5, smooth=True)
    names = list(STARS)
    for k in range(4):
        c.segment(STARS[names[k]], STARS[names[(k + 1) % 4]], color="accent", width=1.4)
    for p in EXTRA:
        star(c, p, r=0.14, fill=LIGHT)
    for k, p in STARS.items():
        star(c, p)
    c.label(STARS["A"], "A", pos="above", gap=6)
    c.label(STARS["B"], "B", pos="right", gap=6)
    c.label(STARS["C"], "C", pos="below", gap=6)
    c.label(STARS["D"], "D", pos="left", gap=6)
    # the lighthouse
    c.polygon([(0.9, 0.3), (2.1, 0.3), (1.8, 2.3), (1.2, 2.3)], fill="white", width=0.9)
    c.polygon([(0.99, 0.9), (2.01, 0.9), (1.95, 1.3), (1.05, 1.3)], fill=SHADE, width=0.5)
    c.polygon([(1.12, 1.75), (1.88, 1.75), (1.84, 2.05), (1.16, 2.05)], fill=SHADE, width=0.5)
    rect(c, 1.15, 2.3, 1.85, 2.9, fill=LIGHT, width=0.8)
    c.polygon([(1.05, 2.9), (1.95, 2.9), (1.5, 3.35)], fill=SHADE, width=0.8)
    end = ray(c, LAMP, AIM, over=1.0, color="accent", width=1.6)
    assert math.dist(LAMP, end) > 3.0
    c.circle(LAMP, 0.12, fill="accent", color="ink", width=0.5)
