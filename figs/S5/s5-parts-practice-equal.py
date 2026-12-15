"""S5, Chapter 1, fig:parts-practice-equal. Four shapes, each with one part shaded: (a) a strip cut into 3 equal
parts, (b) a strip cut into 3 parts at 1/5 and 3/5 of its length, (c) a round cake cut into 4 equal slices, (d) a round
cake cut into 4 slices of 60, 120, 90 and 90 degrees.

Method: the program computes each part as a share of the whole and checks which shapes have equal parts: (a) and (c)
do, (b) and (d) do not.
"""

import math
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import SHADE, cut_strip, kid, strip  # noqa: E402

import numpy as np  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

B_CUTS = [F(1, 5), F(3, 5)]
D_ANGLES = [60, 120, 90, 90]
assert sum(D_ANGLES) == 360 and len(set(D_ANGLES)) > 1
b_parts = [B_CUTS[0], B_CUTS[1] - B_CUTS[0], 1 - B_CUTS[1]]
assert len(set(b_parts)) > 1


def slices(c, angles, r=0.8):
    a0 = 90
    for i, ang in enumerate(angles):
        t = np.radians(np.linspace(a0 - ang, a0, 30))
        pts = [(0, 0)] + [(r * math.cos(x), r * math.sin(x)) for x in t]
        c.polygon(pts, color="ink", width=0.5, fill=SHADE if i == 0 else "white")
        a0 -= ang
    c.circle((0, 0), r, color="ink", width=1.1)


@figure("s5-parts-practice-equal", size=(FULL, 1.45), panels=4, ratios=(1.4, 1.4, 1, 1), alt="Four shapes with one part shaded: a strip in three equal parts, a strip in three parts of different lengths, a round cake in four equal slices, and a round cake in four slices of different sizes.")
def practice_equal(a, b, c, d):
    for k in (a, b, c, d):
        kid(k)
        k.caption = ""
    strip(a, 3, 1, length=2.4, h=0.7)
    cut_strip(b, B_CUTS, shade={0}, length=2.4, h=0.7)
    slices(c, [90, 90, 90, 90])
    slices(d, D_ANGLES)
