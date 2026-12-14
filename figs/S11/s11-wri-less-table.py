"""S11, Chapter 2, fig:wri-less-table. The values of n - 5 and 5 - n for n = 0 to 8, computed by value_table. The
program asserts that they agree only at n = 5, which the table frames."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

NS = list(range(0, 9))


def tikz() -> str:
    code, vals = value_table([("n - 5", lambda n: n - 5), ("5 - n", lambda n: 5 - n)], NS, letter="n", first=1.4,
                             colw=0.75, mark_equal=True)
    assert [j for j in range(len(NS)) if vals[0][j] == vals[1][j]] == [5]
    return code
