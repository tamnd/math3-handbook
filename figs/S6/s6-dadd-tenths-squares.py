"""S6, Chapter 4, fig:dadd-tenths-squares. 0.6 + 0.7 on hundred squares: the first square has 6 shaded columns and 4
hatched columns, the second has 3 hatched columns. The 7 hatched columns fill the first square and spill 3 columns
into the second, so the sum is 1 whole and 3 tenths.

Method: hundred_square() with n = 60 shaded cells and 40 hatched cells, then a second square with 30 hatched cells;
the program checks 60 + 40 = 100 and 40 + 30 = 70.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import hundred_square, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B = 60, 70  # in hundredths
FIRST = 100 - A
assert A + FIRST == 100 and FIRST + (B - FIRST) == B and A + B == 130


@figure("s6-dadd-tenths-squares", size=(WIDE, 1.9), alt="Two hundred squares. The first has 6 shaded columns and 4 hatched columns. The second has 3 hatched columns. Together they show 1 whole and 3 tenths.")
def tenths_squares(c):
    kid(c)
    hundred_square(c, A, at=(0, 0), w=2.0, hatched=FIRST)
    hundred_square(c, 0, at=(2.6, 0), w=2.0, hatched=B - FIRST)
