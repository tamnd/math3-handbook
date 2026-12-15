"""S5, Chapter 4, fig:cmp-cut-again. Two squares of the same size, each cut into 7 rows and 4 columns of 28 equal
small rectangles: (a) the first 3 of 4 columns shaded, 21 small rectangles, which is 3/4; (b) the top 5 of 7 rows
shaded, 20 small rectangles, which is 5/7. The thick lines show the first cuts (4 columns, 7 rows).

Method: the program counts the shaded cells of each square and checks 21/28 = 3/4, 20/28 = 5/7 and 21 > 20.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import cells, kid, square  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

ROWS, COLS = 7, 4
A = cells(range(ROWS), range(3))
B = cells(range(5), range(COLS))
assert F(len(A), ROWS * COLS) == F(3, 4) and F(len(B), ROWS * COLS) == F(5, 7) and len(A) > len(B)
S = 2.4


@figure("s5-cmp-cut-again", size=(FULL, 2.6), panels=2, share=True, alt="Two equal squares, each cut into 7 rows and 4 columns. In the first, 3 of the 4 columns are shaded: 21 small rectangles. In the second, 5 of the 7 rows are shaded: 20 small rectangles.")
def cut_again(a, b):
    kid(a)
    kid(b)
    square(a, ROWS, COLS, shade=A, w=S)
    for k in range(1, COLS):
        a.segment((k * S / COLS, 0), (k * S / COLS, S), color="ink", width=1.3)
    a.caption = "21 of 28"
    square(b, ROWS, COLS, shade=B, w=S)
    for r in range(1, ROWS):
        b.segment((0, r * S / ROWS), (S, r * S / ROWS), color="ink", width=1.3)
    b.caption = "20 of 28"
