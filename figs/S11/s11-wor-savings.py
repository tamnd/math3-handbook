"""S11, Chapter 9, fig:wor-savings. Ana has 40 euros and saves 6 euros each week; Ben has 70 euros and spends 4 euros each
week. The program computes the table of values and asserts that the two rows agree only in week 3."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *


def tikz() -> str:
    code, vals = value_table([("\\text{Ana: } 40 + 6w", lambda w: 40 + 6 * w), ("\\text{Ben: } 70 - 4w", lambda w: 70 - 4 * w)],
                             list(range(0, 7)), letter="{week $w$}", first=2.6, colw=0.85, mark_equal=True)
    assert [j for j in range(7) if vals[0][j] == vals[1][j]] == [3]
    return code
