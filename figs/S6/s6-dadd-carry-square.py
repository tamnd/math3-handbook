"""S6, Chapter 4, fig:dadd-carry-square. 0.47 + 0.35 on one hundred square: 47 shaded cells (4 columns and 7 cells),
then 35 hatched cells that go on down the columns. The 7 and the 5 single cells make 12 cells: a full column and 2
cells, so the sum is 8 columns and 2 cells, 0.82.

Method: hundred_square() with n = 47 and 35 hatched cells after them; the program checks 47 + 35 = 82 = 8 x 10 + 2.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import hundred_square, kid  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B = 47, 35
assert A + B == 82 and divmod(A + B, 10) == (8, 2) and 7 + 5 == 12


@figure("s6-dadd-carry-square", size=(2.2, 2.2), alt="A hundred square with 47 shaded cells and 35 hatched cells after them. Together they fill 8 columns and 2 cells.")
def carry_square(c):
    kid(c)
    hundred_square(c, A, w=2.0, hatched=B)
