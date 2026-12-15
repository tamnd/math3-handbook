"""S6, Chapter 7, fig:rep-opening. The long division 1 / 3 written as 1.0000 / 3: the quotient 0.3333 and, under it,
the remainder 1 that comes back after each step, in the accent colour.

Method: long_steps() divides digit by digit; the rows with a remainder (the rows with no line under them) are
marked. The program checks that every such row is 10 or 1, so the remainder is always 1.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid  # noqa: E402
from _s6_ddiv import long_division, long_steps  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

A, B = "1.0000", 3
_, _, QUOT, ROWS, LAST = long_steps(A, B)
MARK = [i for i, (_, _, under) in enumerate(ROWS) if not under]
assert all(ROWS[i][0] in ("10", "1") for i in MARK) and LAST == 1


@figure("s6-rep-opening", size=(HALF, 2.9), alt="The long division of 1.0000 by 3. The quotient is 0.3333. After each step the remainder is 1 again.")
def opening(c):
    kid(c)
    q = long_division(c, A, B, at=(0.0, 0.0), cw=0.42, rh=0.5, mark=MARK)
    assert q == "0.3333"
