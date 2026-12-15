"""S12, Chapter 2, fig:asum-opening. A star with five points, drawn in one stroke A, C, E, B, D, A. The five angles at
the tips are marked with Mai's readings 37, 36, 38, 35 and 34 degrees, and their sum is 180 degrees.

Method: the five tips lie near a circle, at the directions and distances of TH and R. The code computes the tip
angles, checks that each is within 0.3 degrees of its reading, and checks that the readings add up to 180.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_asum import angle_at, direction, kid, mark, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TH = [102.5, 171.6, 240.8, 314.8, 27.0]
R = [0.941, 0.996, 0.962, 0.943, 1.017]
A, B, C, D, E = (polar((0.0, 0.0), r, t) for r, t in zip(R, TH))
ARMS = {"A": (A, C, D), "B": (B, D, E), "C": (C, E, A), "D": (D, A, B), "E": (E, B, C)}
READ = {"A": 37, "B": 36, "C": 38, "D": 35, "E": 34}
for k, (v, p, q) in ARMS.items():
    assert abs(angle_at(v, p, q) - READ[k]) < 0.3, k
assert sum(READ.values()) == 180
assert abs(sum(angle_at(*ARMS[k]) for k in ARMS) - 180) < 1e-9


@figure("s12-asum-opening", size=(WIDE, 2.4), alt="A star with five points drawn in one stroke. The tips are labelled A, B, C, D and E, and the angles at the tips are marked 37, 36, 38, 35 and 34 degrees.")
def asum_opening(c):
    kid(c)
    c.path([A, C, E, B, D], color="ink", width=1.3, closed=True)
    for k, (v, p, q) in ARMS.items():
        d1, d2 = direction(v, p), direction(v, q)
        if (d2 - d1) % 360 > 180:
            d1, d2 = d2, d1
        mark(c, v, d1, d2, label=rf"{READ[k]}^\circ", r=17)
        c.point(v, k, pos=direction((0, 0), v))
