"""S11, Chapter 5, fig:bal-true-table. The two sides of 2x + 1 = 7 for x = 0 to 5, computed here, with a row that
says true or false. The program checks that the only true column is x = 3; that column is shaded."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

XS = [0, 1, 2, 3, 4, 5]


def tikz() -> str:
    left = [2 * x + 1 for x in XS]
    rows = [["x"] + [num(x) for x in XS], ["2x + 1"] + [num(v) for v in left], ["7"] + ["7"] * len(XS),
            ["{true?}"] + ["{true}" if v == 7 else "{false}" for v in left]]
    true_cols = [j + 1 for j, v in enumerate(left) if v == 7]
    assert true_cols == [4]
    shade = {(i, j) for i in range(1, 4) for j in true_cols}
    return table(0, 0, rows, [1.6] + [1.0] * len(XS), shade=shade, mark={(3, j) for j in true_cols})
