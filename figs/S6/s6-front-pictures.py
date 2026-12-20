"""S6, front matter, fig:s6-front-pictures. The decimal 0.35 in the three pictures of the book: (a) a hundred square
with 35 of 100 cells shaded (3 full columns and 5 cells), (b) a place value chart with the digits 0, 3 and 5 in the
ones, tenths and hundredths, (c) the number line from 0 to 1 in tenths with a point halfway from 0.3 to 0.4.

Method: all three pictures come from the one Fraction 35/100. The digits of (b) are the digits of dec(35/100), and the
point of (c) sits at 35/100 of the unit.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, dnumline, dot, hundred_square, kid, place_chart  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

V = F(35, 100)
S = dec(V)
assert S == "0.35"
ONES, TENTHS, HUNDREDTHS = S[0], S[2], S[3]


@figure("s6-front-pictures", size=(FULL, 1.9), panels=3, ratios=(1, 1.75, 1.75), share=False, alt="The decimal 0.35 as a hundred square with 35 cells shaded, as the digits 0, 3 and 5 in a place value chart, and as a point on a number line halfway between 0.3 and 0.4.")
def front_pictures(a, b, c):
    for k in (a, b, c):
        kid(k)
    hundred_square(a, int(V * 100), w=2.4)
    a.caption = "hundred square"
    place_chart(b, ["ones", "tenths", "hundredths"], [[ONES, TENTHS, HUNDREDTHS]], cw=1.75, ch=0.75, point_after=0, head_size="footnotesize")
    b.caption = "place value chart"
    X = dnumline(c, 0, 1, "0.1", unit=4.5, label_every=5, major="0.5")
    dot(c, X(V), 0.0, label=S, pos="above")
    c.caption = "number line"
