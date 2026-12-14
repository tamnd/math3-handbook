"""S11, Chapter 4, fig:sam-curve-table. The table of 3x + 2 and x^2 + 2x + 2 for x = -2 to 3, computed here. They
agree at x = 0 and x = 1 (framed, checked) and at no other column."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

XS = [-2, -1, 0, 1, 2, 3]


def tikz() -> str:
    code, vals = value_table([("3x + 2", lambda x: 3 * x + 2), ("x^2 + 2x + 2", lambda x: x * x + 2 * x + 2)], XS,
                             first=2.4, colw=0.85, mark_equal=True)
    assert [j for j in range(len(XS)) if vals[0][j] == vals[1][j]] == [2, 3]
    return code
