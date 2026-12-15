"""S7, Chapter 8, fig:circum-three-diameters. The circumference is a little more than three diameters. (a) A circle
with its diameter d. (b) The circumference cut open and laid straight. Under it, three diameters end to end; a small
piece is left over, a little less than a seventh of a diameter.

Method: d is 2 drawing units. The straight circumference is pi x d long; the asserts check that three diameters
fit into it, that the piece left over is 0.14 d to two places, and that it is less than d / 7.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import LIGHT, kid, span  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

D = 2.0
C = math.pi * D
LEFT = C - 3 * D
assert 3 * D < C < 4 * D
assert round(LEFT / D, 2) == 0.14 and LEFT < D / 7


@figure("s7-circum-three-diameters", size=(FULL, 1.6), panels=2, ratios=(2.6, 7.6), share=True, alt="(a) A circle with its diameter d. (b) The circumference laid straight, and under it three diameters end to end with a small piece left over.")
def circum_three(a, b):
    kid(a)
    kid(b)
    a.circle((0, 0), D / 2, color="accent", width=1.4, fill=LIGHT)
    a.segment((-D / 2, 0), (D / 2, 0), color="ink", width=1.0)
    a.text((0, 0.05), "d", pos="above")
    a.caption = "a circle"
    y = 0.9
    b.segment((0, y), (C, y), color="accent", width=2.0)
    b.text((C / 2, y + 0.1), "the circumference, laid straight", pos="above")
    for k in range(3):
        b.polygon([(k * D, 0), ((k + 1) * D, 0), ((k + 1) * D, 0.35), (k * D, 0.35)], fill=LIGHT, width=0.8)
        b.text((k * D + D / 2, 0.17), "d", pos="center")
    b.segment((3 * D, 0.17), (C, 0.17), color="ink", width=0.5, dash="dotted")
    span(b, (3 * D, 0), (C, 0), "", off=(0, -0.35))
    b.text((3 * D + LEFT / 2, -0.45), "a small piece", pos="below")
    b.caption = "about 3 and a seventh diameters"
