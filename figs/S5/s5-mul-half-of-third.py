"""S5, Chapter 9, fig:mul-half-of-third. A half of a third: (a) a square cut into 3 equal columns, the first shaded;
(b) the same square also cut across into 2 equal rows; the top cell of the shaded column is hatched. The square has
6 equal cells, so the hatched cell is 1/6.

Method: 3 columns and 2 rows give 3 x 2 = 6 cells; the program checks 1/2 of 1/3 = 1/6.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import cells, kid, square  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

W = 2.6
assert F(1, 2) * F(1, 3) == F(1, 2 * 3)


@figure("s5-mul-half-of-third", size=(FULL, 1.9), panels=2, share=True, alt="Left: a square cut into three equal columns with the first column shaded. Right: the square also cut across the middle into two rows, making six equal cells; the top cell of the shaded column is hatched.")
def half_of_third(a, b):
    for k in (a, b):
        kid(k)
    square(a, 1, 3, shade=cells(range(1), range(1)), w=W)
    a.caption = ""
    square(b, 2, 3, shade=cells(range(2), range(1)), hatched={(0, 0)}, w=W)
    b.caption = ""
