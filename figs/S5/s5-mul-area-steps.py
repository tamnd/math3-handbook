"""S5, Chapter 9, fig:mul-area-steps. 2/3 of 4/5 with the area model in three steps: (a) a square cut into 5 equal
columns with 4 shaded; (b) the square also cut into 3 equal rows, and the top 2 rows of the shaded columns hatched;
(c) the cells that are shaded and hatched, 8 of the 15 equal cells.

Method: 3 rows and 5 columns give 15 cells; the hatched cells of the shaded columns are 2 x 4 = 8; the program checks
2/3 x 4/5 = 8/15.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import cells, kid, square  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A, B, C, D = 2, 3, 4, 5
W = 2.4
both = cells(range(A), range(C))
assert F(len(both), B * D) == F(A, B) * F(C, D) == F(8, 15)


@figure("s5-mul-area-steps", size=(FULL, 1.6), panels=3, share=True, alt="Three squares. First: five columns, four shaded. Second: also three rows; the top two rows of the four shaded columns are hatched. Third: only the eight cells that are shaded and hatched are shaded, out of fifteen equal cells.")
def area_steps(a, b, c):
    for k in (a, b, c):
        kid(k)
    square(a, 1, D, shade=cells(range(1), range(C)), w=W)
    a.caption = ""
    square(b, B, D, shade=cells(range(B), range(C)), hatched=both, w=W)
    b.caption = ""
    square(c, B, D, shade=both, w=W)
    c.caption = ""
