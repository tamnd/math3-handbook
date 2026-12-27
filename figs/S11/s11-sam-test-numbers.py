"""S11, Chapter 4, fig:sam-test-numbers. The table of 2x and x^2 for x = 0 to 4, computed here. They agree at x = 0
and x = 2 (framed, checked) and nowhere else in the table."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

XS = [0, 1, 2, 3, 4]


ALT = ("A table for x from 0 to 4. The row of 2x reads 0, 2, 4, 6, 8, and the row of x squared reads 0, 1, 4, 9, "
       "16. The equal values under 0 and 2 have a frame.")


@figure("s11-sam-test-numbers", alt=ALT)
def tikz(_canvas) -> str:
    code, vals = value_table([("2x", lambda x: 2 * x), ("x^2", lambda x: x * x)], XS, first=1.4, colw=0.85,
                             mark_equal=True)
    assert [j for j in range(len(XS)) if vals[0][j] == vals[1][j]] == [0, 2]
    return code
