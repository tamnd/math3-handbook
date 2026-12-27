"""S11, Chapter 7, fig:bot-square-table. x^2 = 2x is not linear: its table of values for x = -1 to 4 has two
columns where the sides agree, x = 0 and x = 2 (computed and checked)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

from mhb.figlib import figure  # noqa: E402

XS = [-1, 0, 1, 2, 3, 4]


ALT = ("A table for x from minus 1 to 4. The row of x squared reads 1, 0, 1, 4, 9, 16, and the row of 2x reads "
       "minus 2, 0, 2, 4, 6, 8. The equal values in the columns of 0 and of 2 have a frame.")


@figure("s11-bot-square-table", alt=ALT)
def tikz(_canvas) -> str:
    code, vals = value_table([("x^2", lambda x: x * x), ("2x", lambda x: 2 * x)], XS, mark_equal=True, first=1.2, colw=0.9)
    agree = [x for x, p, q in zip(XS, *vals) if p == q]
    assert agree == [0, 2]
    return code
