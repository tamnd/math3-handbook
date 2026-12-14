"""S11, Chapter 3, fig:lik-value-table. The table of values of 2x + 3x and of 5x for x = -2 to 4, computed here;
the shaded columns are the ones where the rows agree (all of them, as the assert checks)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

XS = [-2, -1, 0, 1, 2, 3, 4]


def tikz() -> str:
    code, vals = value_table([("2x + 3x", lambda x: 2 * x + 3 * x), ("5x", lambda x: 5 * x)], XS, shade_equal=True)
    assert vals[0] == vals[1]
    return code
