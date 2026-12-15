"""S5, Chapter 9, fig:mul-simplify-area. 2/3 x 3/4 = 6/12 = 1/2: (a) the area model with 3 rows and 4 columns, the 6
cells that are in the top 2 rows and the first 3 columns shaded; (b) the same 6 cells moved into the left half of the
square (the first 2 columns), to show that 6/12 is one half.

Method: the shaded cells are 2 x 3 = 6 of 12; (b) shades the cells of the first 2 columns, also 6; the program checks
both counts and 6/12 = 1/2.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import cells, kid, square  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

W = 2.8
a_cells = cells(range(2), range(3))
b_cells = cells(range(3), range(2))
assert len(a_cells) == len(b_cells) == 6
assert F(2, 3) * F(3, 4) == F(6, 12) == F(1, 2)


@figure("s5-mul-simplify-area", size=(FULL, 1.8), panels=2, share=True, alt="Left: a square of three rows and four columns with six cells shaded, the top two rows of the first three columns. Right: the same square with the six cells of the first two columns shaded, which is one half of the square.")
def simplify_area(a, b):
    for k in (a, b):
        kid(k)
    square(a, 3, 4, shade=a_cells, w=W)
    a.caption = ""
    square(b, 3, 4, shade=b_cells, w=W)
    b.caption = ""
