"""S6, Chapter 5, fig:dmul-split. 2.3 x 1.4 as a rectangle cut into four parts: the width is 2 + 0.3 and the height is
1 + 0.4. The parts are 2 x 1 = 2, 0.3 x 1 = 0.3, 2 x 0.4 = 0.8 and 0.3 x 0.4 = 0.12; together 3.22.

Method: the rectangle is drawn to scale from the two sides; each part is labelled with dec() of its area, and the
program checks that the four parts add up to 2.3 x 1.4 = 3.22.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, SHADE, dec, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

XS = [F(2), F("0.3")]
YS = [F(1), F("0.4")]
PARTS = [[x * y for x in XS] for y in YS]
assert dec(sum(sum(r) for r in PARTS)) == "3.22" == dec(sum(XS) * sum(YS))
U = 1.5


@figure("s6-dmul-split", size=(WIDE, 2.6), alt="A rectangle 2.3 wide and 1.4 high, cut into four parts by the widths 2 and 0.3 and the heights 1 and 0.4. The parts are 2, 0.3, 0.8 and 0.12.")
def split(c):
    kid(c)
    xs = [0, float(XS[0]) * U, float(XS[0] + XS[1]) * U]
    ys = [0, float(YS[0]) * U, float(YS[0] + YS[1]) * U]
    fills = [[SHADE, LIGHT], [LIGHT, "white"]]
    for j in range(2):
        for i in range(2):
            rect(c, xs[i], ys[j], xs[i + 1], ys[j + 1], fill=fills[j][i])
    c.label(((xs[0] + xs[1]) / 2, (ys[0] + ys[1]) / 2), dec(PARTS[0][0]), pos="center")
    c.label(((xs[1] + xs[2]) / 2, (ys[0] + ys[1]) / 2), dec(PARTS[0][1]), pos="center", size="normalsize")
    c.label(((xs[0] + xs[1]) / 2, (ys[1] + ys[2]) / 2), dec(PARTS[1][0]), pos="center", size="normalsize")
    c.label(((xs[1] + xs[2]) / 2 + 0.75, (ys[1] + ys[2]) / 2), dec(PARTS[1][1]), pos="right", size="normalsize")
    c.segment(((xs[1] + xs[2]) / 2, (ys[1] + ys[2]) / 2), ((xs[1] + xs[2]) / 2 + 0.75, (ys[1] + ys[2]) / 2),
              color="ink", width=0.5)
    for i in range(2):
        c.brace((xs[i + 1], -0.1), (xs[i], -0.1), dec(XS[i]), size="normalsize")
    for j in range(2):
        c.brace((-0.1, ys[j]), (-0.1, ys[j + 1]), dec(YS[j]), size="normalsize")
