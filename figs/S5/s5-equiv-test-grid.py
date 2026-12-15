"""S5, Chapter 3, fig:equiv-test-grid. Are 2/3 and 3/5 the same amount? Two equal rectangles cut into 3 columns and
5 rows, 15 equal cells each. (a) 2 of the 3 columns are shaded: 10 cells, so 2/3 = 10/15. (b) 3 of the 5 rows are
shaded: 9 cells, so 3/5 = 9/15. 10 is not 9, so the two fractions are not equal.

Method: the cells of the 5 x 3 grid in the first 2 columns, and in the first 3 rows, are shaded; the program checks
the counts 10 and 9 and that 10/15 = 2/3 and 9/15 = 3/5.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import cells, fr, kid, square  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

ROWS, COLS = 5, 3
A = cells(range(ROWS), range(2))
B = cells(range(3), range(COLS))
assert len(A) == 10 and len(B) == 9 and F(len(A), 15) == F(2, 3) and F(len(B), 15) == F(3, 5)
W, H = 2.6, 3.0


@figure("s5-equiv-test-grid", size=(FULL, 3.0), panels=2, share=True, alt="Two equal rectangles, each cut into 3 columns and 5 rows, which makes 15 equal cells. In (a) 2 of the 3 columns are shaded, 10 cells: two thirds is ten fifteenths. In (b) 3 of the 5 rows are shaded, 9 cells: three fifths is nine fifteenths.")
def test_grid(a, b):
    for p in (a, b):
        kid(p)
    square(a, ROWS, COLS, shade=A, w=W, h=H)
    a.label((W / 2, -0.15), f"{fr(2, 3)} = {fr(10, 15)}", pos="below")
    a.caption = "2 of 3 columns"
    square(b, ROWS, COLS, shade=B, w=W, h=H)
    b.label((W / 2, -0.15), f"{fr(3, 5)} = {fr(9, 15)}", pos="below")
    b.caption = "3 of 5 rows"
