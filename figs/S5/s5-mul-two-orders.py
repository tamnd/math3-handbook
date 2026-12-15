"""S5, Chapter 9, fig:mul-two-orders. The order of the factors does not matter: (a) 2/3 of 4/5, a square in 3 rows and
5 columns with 4 columns shaded and the top 2 rows of them hatched; (b) 4/5 of 2/3, a square in 5 rows and 3 columns
with 2 columns shaded and the top 4 rows of them hatched. Both have 8 of 15 cells in both.

Method: (b) is (a) turned a quarter turn; the program counts the cells in both and checks 8/15 twice.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import cells, kid, square  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

W = 2.6
A = cells(range(2), range(4))
B = cells(range(4), range(2))
assert F(len(A), 15) == F(len(B), 15) == F(2, 3) * F(4, 5) == F(4, 5) * F(2, 3)


@figure("s5-mul-two-orders", size=(FULL, 1.8), panels=2, share=True, alt="Two squares of fifteen cells. Left: three rows and five columns, four columns shaded and the top two rows of them hatched. Right: five rows and three columns, two columns shaded and the top four rows of them hatched. Each has eight cells shaded and hatched.")
def two_orders(a, b):
    for k in (a, b):
        kid(k)
    square(a, 3, 5, shade=cells(range(3), range(4)), hatched=A, w=W)
    a.caption = ""
    square(b, 5, 3, shade=cells(range(5), range(2)), hatched=B, w=W)
    b.caption = ""
