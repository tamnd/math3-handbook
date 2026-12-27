"""S11, Chapter 5, fig:bal-never. The two sides of x + 1 = x for seven numbers, computed here. The program checks
that the left side is 1 more than the right side in every column, so no column agrees."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

XS = [-2, -1, 0, 1, 2, 3, 10]


ALT = ("A table for x equal to minus 2, minus 1, 0, 1, 2, 3 and 10. The row of the left side x plus 1 reads minus "
       "1, 0, 1, 2, 3, 4, 11. The row of the right side x reads minus 2, minus 1, 0, 1, 2, 3, 10.")


@figure("s11-bal-never", alt=ALT)
def tikz(_canvas) -> str:
    code, vals = value_table([("{left side $x + 1$}", lambda x: x + 1), ("{right side $x$}", lambda x: x)], XS, colw=0.85, first=2.4)
    assert all(a - b == 1 for a, b in zip(*vals))
    return code
