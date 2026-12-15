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

A, B = "7.35", 3


@figure("s6-ddiv-long-735", size=(HALF, 2.4), alt="ddiv-long-735. The long division 7.35 / 3 = 2.45, written in columns: the quotient over the bar, each product and each remainder under the digits.:The long division of 7.35 by 3. The quotient 2.45 is above the bar, with the point above the point of 7.35.")
def long_735(c):
    kid(c)
    q = long_division(c, A, B, at=(0.0, 0.0), cw=0.42, rh=0.5)
    assert q == dec(F(A) / B, len(A.partition(".")[2]))
