"""S11, Chapter 12, fig:how-tables. Tables of values of the two sides of three equations for x = -1 to 3, computed
here. The framed columns are where the two sides agree; the program checks that there is exactly one such column in
(a), none in (b) and five in (c)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

XS = [-1, 0, 1, 2, 3]
CASES = [
    ([("2x + 3", lambda x: 2 * x + 3), ("5", lambda x: 5)], "one column", 1),
    ([("2x + 3", lambda x: 2 * x + 3), ("2x + 5", lambda x: 2 * x + 5)], "no column", 0),
    ([("2(x + 3)", lambda x: 2 * (x + 3)), ("2x + 6", lambda x: 2 * x + 6)], "every column", 5),
]


def tikz() -> str:
    out = ""
    for i, (exprs, words, n_equal) in enumerate(CASES):
        y = -i * 2.1
        code, vals = value_table(exprs, XS, mark_equal=True, colw=0.8, first=1.6, y=y)
        assert sum(1 for j in range(len(XS)) if vals[0][j] == vals[1][j]) == n_equal
        out += code
        out += text(1.6 + 0.8 * len(XS) + 0.3, y - 0.83, f"({'abc'[i]}) {words}", anchor="west")
    return out
