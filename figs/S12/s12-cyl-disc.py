"""S12, Chapter 11, fig:cyl-disc. (a) A disc of radius r cut into 16 equal sectors and laid out with the sectors
pointing up and down in turn: nearly a rectangle r high and half the circumference, pi r, long (S7, Chapter 9).
(b) A cylinder of radius r and a box with a base pi r by r stand side by side with the same height; a plane at any
height cuts both in a shape of area pi r^2.

Method: in (a) slice k is the sector of angle 360/16 degrees, moved so that its tip sits at k times half the width
of a sector; odd sectors are turned upside down. In (b) s12kit_cyl.cylinder() and s12kit_cyl.prism(). The code checks
that the 16 arcs add up to the circumference and that the two cuts have equal areas.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cyl import CUT, FRONT, SIDE, cylinder, ellipse, poly_area, prism, proj  # noqa: E402

from mhb.figlib import WIDE, figure, tint  # noqa: E402

N, R = 16, 1.0
ANG = 2 * math.pi / N
assert abs(N * ANG * R - 2 * math.pi * R) < 1e-12
W = 2 * R * math.sin(ANG / 2)


def sector(k):
    up = k % 2 == 0
    tip = (k * W / 2, 0.0 if up else R * math.cos(ANG / 2))
    mid = math.pi / 2 if up else -math.pi / 2
    arc = [mid - ANG / 2 + ANG * i / 8 for i in range(9)]
    return [tip] + [(tip[0] + R * math.cos(t), tip[1] + R * math.sin(t)) for t in arc]


B0 = (1.3, 0.6, 0.0)
BASE = [(B0[0], B0[1], 0), (B0[0] + math.pi * R, B0[1], 0), (B0[0] + math.pi * R, B0[1] + R, 0),
        (B0[0], B0[1] + R, 0)]
assert abs(poly_area(BASE) - math.pi * R * R) < 1e-12
H, Z = 2.0, 1.2
GLASS = (tint("accent", 0.93), tint("accent", 0.8), tint("accent", 0.88))


@figure("s12-cyl-disc", size=(WIDE, 1.9), panels=2, share=False, ratios=(1.2, 1.0), alt="Two panels. In the first, sixteen equal sectors of a disc lie in a row, pointing up and down in turn, and make a shape that is nearly a rectangle, pi r long and r high. In the second, a cylinder of radius r and a box with a base pi r by r have the same height, and a flat cut at one height gives shaded shapes of the same area in both.")
def disc(a, b):
    for k in range(N):
        a.polygon(sector(k), fill=FRONT if k % 2 == 0 else SIDE, width=0.5)
    y0 = -0.3
    a.segment((0.0, y0), ((N - 1) * W / 2 + W / 2, y0), color="muted", width=0.4)
    a.label(((N * W / 2) / 2, y0), r"\pi r", pos="below")
    a.arrow((-0.75 * W, 0.0), (-0.75 * W, R * math.cos(ANG / 2)), width=0.5, both=True)
    a.label((-0.75 * W, R / 2), "r", pos="left")
    a.caption = "the sectors of a disc"
    cylinder(b, (0, 0, 0), R, H, colors=GLASS)
    prism(b, BASE, (0, 0, H), colors=GLASS)
    b.polygon(ellipse((0, 0, Z), R), fill=CUT, width=0.7)
    b.polygon([proj((x, y, Z)) for x, y, _ in BASE], fill=CUT, width=0.7)
    b.caption = "equal cuts"
