"""S5, Chapter 9, fig:mul-unit-grid. Why 1/3 of 1/4 is 1/12: a square cut into 4 equal columns and 3 equal rows. The
first column (1/4) is shaded; one of its 3 cells (1/3 of the column) is hatched. Labels: 1/4 under the first column
and 1/3 at the side of the top row.

Method: the grid has 3 x 4 = 12 equal cells and the hatched part is one of them; the program checks it.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import cells, fr, kid, square  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

ROWS, COLS, W = 3, 4, 3.2
assert F(1, ROWS) * F(1, COLS) == F(1, ROWS * COLS) == F(1, 12)


@figure("s5-mul-unit-grid", size=(HALF, 2.2), alt="A square cut into four columns and three rows, twelve equal cells. The first column is shaded and labelled one quarter; its top cell is also hatched, and the top row is labelled one third.")
def unit_grid(c):
    kid(c)
    square(c, ROWS, COLS, shade=cells(range(ROWS), range(1)), hatched={(0, 0)}, w=W)
    c.brace((W / COLS, -0.1), (0, -0.1), fr(1, COLS))
    c.brace((-0.1, W - W / ROWS), (-0.1, W), fr(1, ROWS))
