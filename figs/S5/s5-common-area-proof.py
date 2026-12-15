"""S5, Chapter 6, fig:common-area-proof. Why 2/3 + 1/4 = 11/12: (a) a square cut into 3 columns, with 2 columns
shaded, and then into 4 rows: 8 of 12 cells; (b) the same square cut into 4 rows, with 1 row hatched, and then into 3
columns: 3 of 12 cells; (c) a strip of 12 twelfths with 8 shaded and 3 hatched.

Method: the cells are the rows x columns of a 4 by 3 grid; the program checks 2/3 = 8/12, 1/4 = 3/12 and the sum
(2 x 4 + 1 x 3) / (3 x 4) = 11/12.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import cells, fr, kid, square, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A, B, C, D = 2, 3, 1, 4
ROWS, COLS = D, B
FIRST = cells(range(ROWS), range(A))
SECOND = cells(range(C), range(COLS))
assert F(len(FIRST), ROWS * COLS) == F(A, B) and F(len(SECOND), ROWS * COLS) == F(C, D)
assert F(A, B) + F(C, D) == F(A * D + C * B, B * D) == F(11, 12)
S = 1.8


@figure("s5-common-area-proof", size=(FULL, 2.2), panels=3, ratios=(1, 1, 1.9), alt="Left: a square in 12 equal cells, 3 columns by 4 rows, with 2 columns shaded, eight twelfths. Middle: the same square with the top row hatched, three twelfths. Right: a strip of 12 twelfths with 8 shaded and 3 hatched, eleven twelfths.")
def area_proof(a, b, c):
    for k in (a, b, c):
        kid(k)
        k.caption = ""
    square(a, ROWS, COLS, shade=FIRST, w=S)
    a.label((S / 2, -0.2), fr(2, 3) + "=" + fr(8, 12), pos="below")
    square(b, ROWS, COLS, hatched=SECOND, w=S)
    b.label((S / 2, -0.2), fr(1, 4) + "=" + fr(3, 12), pos="below")
    strip(c, 12, 8, at=(0, 0.55), length=3.6, h=0.7, hatched={8, 9, 10})
    c.label((1.8, 0.35), fr(8, 12) + "+" + fr(3, 12) + "=" + fr(11, 12), pos="below")
