"""S6, Chapter 2, fig:dpl-ten-copies. Why 10 x 0.04 = 0.4: (a) a hundred square with 4 cells shaded at the top of
each of its 10 columns, ten copies of 0.04; (b) the same 40 cells moved into 4 full columns, which are 4 tenths.

Method: (a) shades the cells (column, row) with row < 4 in every column, (b) shades the first 40 cells column by
column; both counts are 10 x 4 = 40, and 40/100 = 4/10.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import SHADE, THIN, dec, hundred_square, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

COPIES, PART = 10, 4  # 10 copies of 4 hundredths
assert COPIES * F(PART, 100) == F(4, 10) and dec(F(PART, 100)) == "0.04"
W = 2.6


@figure("s6-dpl-ten-copies", size=(WIDE, 2.0), alt="Two hundred squares. In the first, 4 cells at the top of each of the 10 columns are shaded: ten copies of 0.04. In the second, the same 40 cells fill 4 whole columns: 0.4.")
def ten_copies(c):
    kid(c)
    s = hundred_square(c, 0, at=(0, 0), w=W)
    for col in range(COPIES):
        for row in range(PART):
            x, y = col * s, W - (row + 1) * s
            rect(c, x, y, x + s, y + s, fill=SHADE, width=THIN)
    rect(c, 0, 0, W, W, fill=None, width=1.1)
    c.label((W / 2, W + 0.1), r"10 \times 0.04", pos="above")
    c.label((W + 0.8, W / 2), "=", pos="center")
    hundred_square(c, COPIES * PART, at=(W + 1.6, 0), w=W)
    c.label((W + 1.6 + W / 2, W + 0.1), dec(F(COPIES * PART, 100)), pos="above")
