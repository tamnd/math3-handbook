"""S11, Chapter 5, fig:bal-true-table. The two sides of 2x + 1 = 7 for x = 0 to 5, computed here, with a row that
says true or false. The program checks that the only true column is x = 3; that column is shaded."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

XS = [0, 1, 2, 3, 4, 5]


ALT = ("A table for x from 0 to 5. The row of 2x plus 1 reads 1, 3, 5, 7, 9, 11, and the row of the right side has "
       "7 in every column. The last row says false in every column but the one of x equal to 3, which is tinted "
       "and says true.")


@figure("s11-bal-true-table", alt=ALT)
def tikz(_canvas) -> str:
    left = [2 * x + 1 for x in XS]
    rows = [["x"] + [num(x) for x in XS], ["2x + 1"] + [num(v) for v in left], ["7"] + ["7"] * len(XS),
            ["{true?}"] + ["{true}" if v == 7 else "{false}" for v in left]]
    true_cols = [j + 1 for j, v in enumerate(left) if v == 7]
    assert true_cols == [4]
    shade = {(i, j) for i in range(1, 4) for j in true_cols}
    return table(0, 0, rows, [1.6] + [1.0] * len(XS), shade=shade, mark={(3, j) for j in true_cols})
