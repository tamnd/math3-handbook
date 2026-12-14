"""S11, Chapter 5, fig:bal-never. The two sides of x + 1 = x for seven numbers, computed here. The program checks
that the left side is 1 more than the right side in every column, so no column agrees."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

XS = [-2, -1, 0, 1, 2, 3, 10]


def tikz() -> str:
    code, vals = value_table([("{left side $x + 1$}", lambda x: x + 1), ("{right side $x$}", lambda x: x)], XS, colw=0.85, first=2.4)
    assert all(a - b == 1 for a, b in zip(*vals))
    return code
