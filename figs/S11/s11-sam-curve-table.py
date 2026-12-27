"""S11, Chapter 4, fig:sam-curve-table. The table of 3x + 2 and x^2 + 2x + 2 for x = -2 to 3, computed here. They
agree at x = 0 and x = 1 (framed, checked) and at no other column."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

XS = [-2, -1, 0, 1, 2, 3]


ALT = ("A table for x from minus 2 to 3. The row of 3x plus 2 reads minus 4, minus 1, 2, 5, 8, 11. The row of x "
       "squared plus 2x plus 2 reads 2, 1, 2, 5, 10, 17. The equal values under 0 and 1 have a frame.")


@figure("s11-sam-curve-table", alt=ALT)
def tikz(_canvas) -> str:
    code, vals = value_table([("3x + 2", lambda x: 3 * x + 2), ("x^2 + 2x + 2", lambda x: x * x + 2 * x + 2)], XS,
                             first=2.4, colw=0.85, mark_equal=True)
    assert [j for j in range(len(XS)) if vals[0][j] == vals[1][j]] == [2, 3]
    return code
