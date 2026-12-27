"""S11, Chapter 9, fig:wor-savings. Ana has 40 euros and saves 6 euros each week; Ben has 70 euros and spends 4 euros each
week. The program computes the table of values and asserts that the two rows agree only in week 3."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402


ALT = ("A table for the weeks w from 0 to 6. The row of Ana, 40 plus 6w, reads 40, 46, 52, 58, 64, 70, 76. The row "
       "of Ben, 70 minus 4w, reads 70, 66, 62, 58, 54, 50, 46. The two values 58 in week 3 have a frame.")


@figure("s11-wor-savings", alt=ALT)
def tikz(_canvas) -> str:
    code, vals = value_table([("\\text{Ana: } 40 + 6w", lambda w: 40 + 6 * w), ("\\text{Ben: } 70 - 4w", lambda w: 70 - 4 * w)],
                             list(range(0, 7)), letter="{week $w$}", first=2.6, colw=0.85, mark_equal=True)
    assert [j for j in range(7) if vals[0][j] == vals[1][j]] == [3]
    return code
