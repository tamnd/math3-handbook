"""S6, Chapter 9, fig:pcent-fifths. A hundred square cut by thick lines into 5 equal bands of 2 rows (20 cells each).
Three bands are shaded: 3/5 of the square, 60 cells, 60 %.

Method: square(10, 10) with the rows 0..5 shaded; a thick line every 2 rows; asserts check 3/5 = 60/100.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import cells, kid, square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

BANDS = 3
SH = cells(range(2 * BANDS), range(10))
assert F(BANDS, 5) == F(len(SH), 100) == F(60, 100)
W = 2.6


@figure("s6-pcent-fifths", size=(WIDE, 2.1), alt="A hundred square cut into 5 equal bands of 20 cells. Three bands are shaded, 60 cells.")
def fifths(c):
    kid(c)
    square(c, 10, 10, shade=SH, w=W)
    for b in range(1, 5):
        y = W - b * W / 5
        c.segment((0, y), (W, y), color="ink", width=1.4)
    for b in range(5):
        c.text((W + 0.15, W - (b + 0.5) * W / 5), "20 cells", pos="right", size="small")
