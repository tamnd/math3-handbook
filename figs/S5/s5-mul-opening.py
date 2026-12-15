"""S5, Chapter 9, fig:mul-opening. Kim's cake: a rectangle cut into 4 equal columns, 3 of them shaded (the 3/4 that is
left); a cut across the middle halves the shaded part, and the top half of it is hatched (the part that Ben eats).

Method: 4 columns and 2 rows make 8 equal cells; Ben's cells are 3 of the 8, and the program checks 1/2 of 3/4 = 3/8.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import cells, kid, square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

ROWS, COLS, LEFT = 2, 4, 3
left = cells(range(ROWS), range(LEFT))
ben = cells(range(1), range(LEFT))
assert F(len(ben), ROWS * COLS) == F(1, 2) * F(LEFT, COLS) == F(3, 8)


@figure("s5-mul-opening", size=(WIDE, 1.9), alt="A rectangular cake cut into four equal columns. Three columns are shaded. A cut across the middle halves them, and the top half of the three shaded columns is also hatched.")
def opening(c):
    kid(c)
    square(c, ROWS, COLS, shade=left, hatched=ben, w=6.0, h=3.0)
