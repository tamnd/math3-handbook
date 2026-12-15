"""S4, Chapter 5, fig:s4-lmul-practice. Two pictures for the exercises. (a) The grid for 37 x 24 with empty parts:
37 is cut into 30 and 7, and 24 into 20 and 4. (b) Kim's work for 53 x 34: her first row is 202, but 53 x 4 is 212.

Method: area() draws the grid with all four parts left empty; long_mult() draws Kim's rows as given; the program
checks the right answers 888 and 1802, and Kim's wrong sum 202 + 1590 = 1792.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_lmul import area, check, long_mult, partials  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

check("37 x 24", 37 * 24, 888)
check("rows 53 x 34", partials(53, 34), [212, 1590])
check("Kim", 202 + 1590, 1792)


@figure("s4-lmul-practice", size=(WIDE, 2.4), panels=2, ratios=(1.2, 1), share=False, alt="Left: a grid for 37 times 24, with 37 cut into 30 and 7 and 24 cut into 20 and 4, and four empty parts. Right: Kim's long multiplication of 53 by 34, with the rows 202 and 1590 and the sum 1792.")
def practice(a, b):
    kid(a)
    kid(b)
    area(a, [30, 7], [20, 4], [2.2, 1.1], [1.4, 0.7], blanks={(0, 0), (0, 1), (1, 0), (1, 1)})
    a.caption = "a grid to fill"
    long_mult(b, 53, 34, rows=["202", "1590"], result="1792", zeros=[0, 1])
    b.caption = "Kim's work"
