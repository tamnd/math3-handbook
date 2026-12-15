"""S6, Chapter 6, fig

Method: long_steps() divides digit by digit; the program checks the quotient against the exact quotient of the
two numbers.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid  # noqa: E402
from _s6_ddiv import long_division  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

A, B = "7.00", 4


@figure("s6-ddiv-long-7by4", size=(HALF, 2.4), alt="ddiv-long-7by4. The long division 7 / 4 written as 7.00 / 4 = 1.75: two zeros after the point let the division go on past the ones.:The long division of 7.00 by 4. The quotient 1.75 is above the bar.")
def long_7by4(c):
    kid(c)
    q = long_division(c, A, B, at=(0.0, 0.0), cw=0.42, rh=0.5)
    assert q == dec(F(A) / B, len(A.partition(".")[2]))
