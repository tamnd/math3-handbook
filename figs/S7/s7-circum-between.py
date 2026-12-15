"""S7, Chapter 8, fig:circum-between. Pi is between 3 and 4. (a) A regular hexagon inside a circle of radius r: it is
six equilateral triangles, so each side is r and the way round the hexagon is 6 r = 3 d. The circle goes outside it,
so its circumference is more than 3 d. (b) A square around the same circle: each side is d, so the way round the
square is 4 d. The circumference is less than 4 d.

Method: r is 2. The asserts check the six sides of the hexagon against r, the perimeters 3 d and 4 d, and that the
circumference pi d lies between them.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import LIGHT, PALE, kid, length, ngon  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

O = (0.0, 0.0)
R = 2.0
D = 2 * R
HEX = ngon(O, R, 6, a0=0)
SQ = [(-R, -R), (R, -R), (R, R), (-R, R)]
assert all(abs(math.dist(p, q) - R) < 1e-12 for p, q in zip(HEX, HEX[1:] + HEX[:1]))
assert abs(length(HEX, closed=True) - 3 * D) < 1e-12 and abs(length(SQ, closed=True) - 4 * D) < 1e-12
assert 3 * D < math.pi * D < 4 * D


@figure("s7-circum-between", size=(FULL, 2.0), panels=2, share=True, alt="(a) A regular hexagon inside a circle, cut into six equilateral triangles with sides equal to the radius r. (b) A square around the same circle, with sides equal to the diameter d.")
def circum_between(a, b):
    kid(a)
    kid(b)
    a.polygon(HEX, fill=PALE, width=1.0)
    for p in HEX:
        a.segment(O, p, color="muted", width=0.5)
    a.circle(O, R, color="accent", width=1.4)
    a.point(O)
    for k in range(6):
        p, q = HEX[k], HEX[(k + 1) % 6]
        a.equal_marks(p, q, 1)
    a.text(((HEX[0][0] + HEX[1][0]) / 2, (HEX[0][1] + HEX[1][1]) / 2), "r", pos="below left")
    a.text((HEX[0][0] / 2, -0.05), "r", pos="below")
    a.caption = "a hexagon inside: 3 d"
    b.polygon(SQ, fill=PALE, width=1.0)
    b.circle(O, R, color="accent", width=1.4, fill=LIGHT)
    b.segment((-R, 0), (R, 0), color="ink", width=0.8)
    b.text((0, 0.05), "d", pos="above")
    b.text((0, -R), "d", pos="below")
    b.point(O)
    b.caption = "a square outside: 4 d"
