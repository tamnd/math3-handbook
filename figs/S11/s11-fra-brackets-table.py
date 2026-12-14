"""S11, Chapter 8, fig:fra-brackets-table. The values of 3(x - 2) and 2(x + 1). They agree only at x = 8, the solution of 3(x - 2) = 2(x + 1)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

XS = [5, 6, 7, 8, 9, 10]


def tikz() -> str:
    code, vals = value_table([("3(x - 2)", lambda x: 3 * (x - 2)), ("2(x + 1)", lambda x: 2 * (x + 1))], XS,
                             first=1.9, colw=0.9, mark_equal=True)
    assert [x for x, a, b in zip(XS, *vals) if a == b] == [8]
    return code
