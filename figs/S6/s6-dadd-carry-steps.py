"""S6, Chapter 4, fig:dadd-carry-steps. 3.67 + 2.85 in columns, one place at a time: (a) the hundredths, 7 + 5 = 12:
write 2 and carry 1 tenth; (b) the tenths, 1 + 6 + 8 = 15: write 5 and carry 1 one; (c) the ones, 1 + 3 + 2 = 6. The
place that is worked on is tinted.

Method: dcolumns() with mark for the tinted place, hide for the places not done yet and carries for the carries made so
far. The program checks the three places and the sum 6.52.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid  # noqa: E402
from s6_dcol import dcolumns  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

assert 7 + 5 == 12 and 1 + 6 + 8 == 15 and 1 + 3 + 2 == 6
assert dec(F("3.67") + F("2.85")) == "6.52"
R = ["3.67", "2.85"]


@figure("s6-dadd-carry-steps", size=(FULL * 0.8, 2.1), panels=3, alt="3.67 plus 2.85 in columns in three steps. The hundredths give 12, so 2 is written and 1 tenth is carried. The tenths give 15, so 5 is written and 1 one is carried. The ones give 6. The sum is 6.52.")
def steps(a, b, c):
    for k in (a, b, c):
        kid(k)
    dcolumns(a, R, "+", "6.52", mark=-2, hide={0, -1}, carries={-1: "1"}, result_point=False)
    a.caption = "hundredths"
    dcolumns(b, R, "+", "6.52", mark=-1, hide={0}, carries={-1: "1", 0: "1"})
    b.caption = "tenths"
    dcolumns(c, R, "+", "6.52", mark=0, carries={-1: "1", 0: "1"})
    c.caption = "ones"
