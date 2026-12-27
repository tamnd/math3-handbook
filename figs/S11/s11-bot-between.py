"""S11, Chapter 7, fig:bot-between. 6x + 5 = 2x + 7 has the solution 1/2. A table with steps of 1/4 from 0 to 1
finds the column where the sides agree (computed with fractions and checked)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *
from fractions import Fraction as Fr

from mhb.figlib import figure  # noqa: E402

XS = [Fr(0), Fr(1, 4), Fr(1, 2), Fr(3, 4), Fr(1)]


ALT = ("A table for x equal to 0, one quarter, one half, three quarters and 1. The row of 6x plus 5 reads 5, 13 "
       "halves, 8, 19 halves, 11. The row of 2x plus 7 reads 7, 15 halves, 8, 17 halves, 9. The two values 8 under "
       "one half have a frame.")


@figure("s11-bot-between", alt=ALT)
def tikz(_canvas) -> str:
    code, vals = value_table([("6x + 5", lambda x: 6 * x + 5), ("2x + 7", lambda x: 2 * x + 7)], XS, mark_equal=True,
                             first=1.6, colw=1.0)
    assert [x for x, p, q in zip(XS, *vals) if p == q] == [Fr(1, 2)]
    return code
