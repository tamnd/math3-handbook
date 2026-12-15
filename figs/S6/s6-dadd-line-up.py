"""S6, Chapter 4, fig:dadd-line-up. 2.35 + 1.4 written in columns two ways: (a) the last digits under each other, which
adds 4 tenths to 5 hundredths and gives the wrong sum 2.49; (b) the points under each other, with a 0 written after
1.4, which gives 3.75.

Method: dcolumns() with align="right" for (a) and align="point" for (b); the program checks that 235 + 14 = 249 (the
digits of the wrong sum) and that 2.35 + 1.40 = 3.75.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid  # noqa: E402
from s6_dcol import dcolumns  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

assert 235 + 14 == 249
assert dec(F("2.35") + F("1.40")) == "3.75"


@figure("s6-dadd-line-up", size=(WIDE * 0.8, 1.9), panels=2, share=False, alt="Two ways to write 2.35 plus 1.4 in columns. In the first, the last digits are under each other and the sum is 2.49, which is wrong. In the second, the points are under each other, 1.4 is written as 1.40, and the sum is 3.75.")
def line_up(a, b):
    kid(a)
    kid(b)
    dcolumns(a, ["2.35", "1.4"], "+", "2.49", align="right", accent={(2, 0), (2, 1), (2, 2)})
    a.caption = "last digits lined up"
    dcolumns(b, ["2.35", "1.40"], "+", "3.75", align="point", accent={(1, -2)})
    b.caption = "points lined up"
