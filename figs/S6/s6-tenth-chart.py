"""S6, Chapter 1, fig:tenth-chart. A place value chart with the columns ones, tenths and hundredths and four rows:
0.3, 0.35, 2.05 and 1.4. A point sits on the line after the ones in each row.

Method: the digits of each row are read from dec(v, 2) for v in the list, so 0.3 shows a 0 in the hundredths only when
the row asks for it; the rows ask for exactly the digits that the decimal has.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid, place_chart  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

VALS = ["0.3", "0.35", "2.05", "1.4"]


def digits(v):
    s = dec(F(v))
    assert s == v
    whole, frac = s.split(".")
    frac = frac.ljust(2)
    return [whole, frac[0], frac[1].strip()]


@figure("s6-tenth-chart", size=(WIDE, 2.0), alt="A place value chart with columns ones, tenths and hundredths. The rows show 0.3, 0.35, 2.05 and 1.4.")
def chart(c):
    kid(c)
    place_chart(c, ["ones", "tenths", "hundredths"], [digits(v) for v in VALS], cw=1.9, ch=0.6, point_after=0,
                head_size="small")
