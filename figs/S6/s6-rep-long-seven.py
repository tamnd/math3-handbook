"""S6, Chapter 7, fig:rep-long-seven. The long division 1.000000 / 7 = 0.142857: six remainders 3, 2, 6, 4, 5 and then
1 again, so the digits start over.

Method: long_steps() divides digit by digit; the remainder rows are marked. The program checks that the last
remainder is 1, the number that we started with.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid  # noqa: E402
from _s6_ddiv import long_division, long_steps  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

A, B = "1.000000", 7
_, _, QUOT, ROWS, LAST = long_steps(A, B)
MARK = [i for i, (_, _, under) in enumerate(ROWS) if not under]
assert LAST == 1


@figure("s6-rep-long-seven", size=(HALF, 3.6), alt="The long division of 1.000000 by 7. The quotient is 0.142857. The remainders are 3, 2, 6, 4, 5 and then 1 again.")
def long_seven(c):
    kid(c)
    q = long_division(c, A, B, at=(0.0, 0.0), cw=0.42, rh=0.45, mark=MARK)
    assert q == "0.142857"
