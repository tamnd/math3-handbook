"""S6, Chapter 7, fig:rep-sixth. The long division 1.0000 / 6 = 0.1666: the first remainder is 4, and then 4 comes
again and again, so the 6 repeats but the 1 does not.

Method: long_steps() divides digit by digit; the remainder rows are marked. The program checks that the remainders
after the first step are all 4.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid  # noqa: E402
from _s6_ddiv import long_division, long_steps  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

A, B = "1.0000", 6
_, _, QUOT, ROWS, LAST = long_steps(A, B)
MARK = [i for i, (_, _, under) in enumerate(ROWS) if not under]
assert [ROWS[i][0] for i in MARK] == ["40", "40", "40", "4"] and LAST == 4


@figure("s6-rep-sixth", size=(HALF, 2.9), alt="The long division of 1.0000 by 6. The quotient is 0.1666. The first remainder is 4, and after each step the remainder is 4 again.")
def sixth(c):
    kid(c)
    q = long_division(c, A, B, at=(0.0, 0.0), cw=0.42, rh=0.5, mark=MARK)
    assert q == "0.1666"
