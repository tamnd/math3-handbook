"""S12, Chapter 6, fig:simf-same-pi. Two circles with the same centre O and the radii 1 and 2, each with a regular
hexagon inside. The enlargement from O with the scale factor 2 takes the small circle onto the large one, and the
small hexagon onto the large hexagon. So perimeter / diameter is the same for both hexagons.

Method: the corners of the hexagons are at the angles 0, 60, ..., 300 degrees. The code checks that each large
corner is twice the small one and that both hexagons give perimeter / diameter = 3.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_simf import IMAGE, LINE, START, P, dist, enlarge  # noqa: E402

from mhb.figlib import figure  # noqa: E402

O = P(0, 0)
HEX1 = [P(math.cos(math.radians(60 * i + 15)), math.sin(math.radians(60 * i + 15))) for i in range(6)]
HEX2 = [enlarge(p, O, 2) for p in HEX1]


def per(h):
    return sum(dist(h[i], h[(i + 1) % 6]) for i in range(6))


assert abs(per(HEX1) / 2 - 3) < 1e-9 and abs(per(HEX2) / 4 - 3) < 1e-9


@figure("s12-simf-same-pi", size=(2.4, 2.4), alt="Two circles with the same centre O, one twice as wide as the other. A regular hexagon sits inside each circle with its corners on the circle. Dashed rays from O go through the corners of both hexagons.")
def simf_same_pi(a):
    a.circle(O, 2, color="accent", width=1.0)
    a.polygon(HEX2, fill=IMAGE, color="accent", width=LINE)
    a.circle(O, 1, color="ink", width=1.0)
    a.polygon(HEX1, fill=START, color="ink", width=LINE)
    for p in HEX2:
        a.segment(O, p, color="muted", dash="dashed", width=0.5)
    a.point(O)
    a.label(O, "O", pos=-75, gap=5)  # between two dashed diameters
    a.label(HEX1[0], "P", pos=-40)  # below the dashed line OP'
    a.label(HEX2[0], "P'", pos="right")
