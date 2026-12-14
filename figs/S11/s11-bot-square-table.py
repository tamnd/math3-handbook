"""S11, Chapter 7, fig:bot-square-table. x^2 = 2x is not linear: its table of values for x = -1 to 4 has two
columns where the sides agree, x = 0 and x = 2 (computed and checked)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

XS = [-1, 0, 1, 2, 3, 4]


def tikz() -> str:
    code, vals = value_table([("x^2", lambda x: x * x), ("2x", lambda x: 2 * x)], XS, mark_equal=True, first=1.2, colw=0.9)
    agree = [x for x, p, q in zip(XS, *vals) if p == q]
    assert agree == [0, 2]
    return code
