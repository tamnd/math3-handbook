"""S5, Chapter 6, fig:common-area-halves-thirds. Halves and thirds as sixths: (a) a square cut into 2 columns, each
cut into 3, with the left column shaded: 1/2 = 3/6; (b) the same square cut into 3 rows, each cut into 2, with the top
row hatched: 1/3 = 2/6; (c) a strip of 6 sixths with 3 shaded and 2 hatched: 5/6.

Method: both squares are 3 rows by 2 columns of cells; the program counts the cells and checks 3/6 = 1/2, 2/6 = 1/3
and 3/6 + 2/6 = 5/6.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import cells, fr, kid, square, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

ROWS, COLS = 3, 2
HALF = cells(range(ROWS), range(1))
THIRD = cells(range(1), range(COLS))
assert F(len(HALF), ROWS * COLS) == F(1, 2) and F(len(THIRD), ROWS * COLS) == F(1, 3)
assert F(len(HALF) + len(THIRD), 6) == F(5, 6)
S = 1.8


@figure("s5-common-area-halves-thirds", size=(FULL, 2.2), panels=3, ratios=(1, 1, 1.9), alt="Left: a square in 6 equal cells with the left column of 3 cells shaded, one half. Middle: the same square with the top row of 2 cells hatched, one third. Right: a strip of 6 sixths with 3 shaded and 2 hatched, five sixths.")
def halves_thirds(a, b, c):
    for k in (a, b, c):
        kid(k)
        k.caption = ""
    square(a, ROWS, COLS, shade=HALF, w=S)
    a.label((S / 2, -0.2), fr(1, 2) + "=" + fr(3, 6), pos="below")
    square(b, ROWS, COLS, hatched=THIRD, w=S)
    b.label((S / 2, -0.2), fr(1, 3) + "=" + fr(2, 6), pos="below")
    strip(c, 6, 3, at=(0, 0.55), length=3.6, h=0.7, hatched={3, 4})
    c.label((1.8, 0.35), fr(3, 6) + "+" + fr(2, 6) + "=" + fr(5, 6), pos="below")
