"""S5, Chapter 10, fig:fdiv-share-area. 2/3 divided by 4 with the area model: (a) a square in 3 columns with 2 shaded;
(b) the square also cut across into 4 rows; the top row of the shaded columns is hatched: 2 of 12 cells, 1/6.

Method: sharing 2/3 into 4 equal parts is 1/4 of 2/3; the program checks (2/3) / 4 = 2/12 = 1/6.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import cells, kid, square  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

W = 2.6
assert F(2, 3) / 4 == F(1, 4) * F(2, 3) == F(2, 12) == F(1, 6)


@figure("s5-div-share-area", size=(FULL, 1.9), panels=2, share=True, alt="Left: a square cut into three columns with two shaded. Right: the square also cut into four rows; the top row of the two shaded columns is hatched, two cells of twelve.")
def share_area(a, b):
    for k in (a, b):
        kid(k)
        k.caption = ""
    square(a, 1, 3, shade=cells(range(1), range(2)), w=W)
    square(b, 4, 3, shade=cells(range(4), range(2)), hatched=cells(range(1), range(2)), w=W)
