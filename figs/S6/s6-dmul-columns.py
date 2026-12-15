"""S6, Chapter 5, fig:dmul-columns. 2.35 x 3 in columns, the 3 under the last digit: 5 x 3 = 15, write 5 and carry 1;
3 x 3 + 1 = 10, write 0 and carry 1; 2 x 3 + 1 = 7. The product is 7.05, with 2 digits after the point.

Method: dcolumns() with align="right" and the two carries; the program checks 235 x 3 = 705 and 2.35 x 3 = 7.05.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid  # noqa: E402
from s6_dcol import dcolumns  # noqa: E402

from mhb.figlib import figure  # noqa: E402

assert 235 * 3 == 705 and dec(F("2.35") * 3) == "7.05"
assert 5 * 3 == 15 and 3 * 3 + 1 == 10 and 2 * 3 + 1 == 7


@figure("s6-dmul-columns", size=(2.2, 2.0), alt="2.35 times 3 in columns, with the 3 under the 5. Small carries of 1 sit over the 3 and the 2. The product is 7.05.")
def columns(c):
    kid(c)
    dcolumns(c, ["2.35", "3"], "x", "7.05", align="right", carries={1: "1", 2: "1"})
