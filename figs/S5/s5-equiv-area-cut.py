"""S5, Chapter 3, fig:equiv-area-cut. Why 2/3 = 8/12: (a) a square cut into 3 equal columns with 2 shaded; (b) the same
square, with each column cut into 4 equal pieces by 3 rows of cuts. The shaded part does not change, and it is now 8 of
12 equal pieces.

Method: the cells of the 4 x 3 grid in the first 2 columns are shaded; the program checks 2 x 4 = 8 shaded cells of
3 x 4 = 12, and 8/12 = 2/3.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import cells, fr, kid, square  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A, B, K = 2, 3, 4
SH = cells(range(K), range(A))
assert len(SH) == A * K and F(len(SH), B * K) == F(A, B)
W = 3.0


@figure("s5-equiv-area-cut", size=(FULL, 2.6), panels=2, share=True, alt="Two equal squares. In (a) the square is cut into 3 equal columns and 2 columns are shaded: two thirds. In (b) the same square is also cut by 3 lines across into 4 rows, so it has 12 equal pieces, and the same 8 pieces are shaded: eight twelfths.")
def area_cut(a, b):
    for p in (a, b):
        kid(p)
    square(a, 1, B, shade=cells(range(1), range(A)), w=W)
    a.label((W / 2, -0.15), f"{fr(A, B)}", pos="below")
    a.caption = "3 equal parts"
    square(b, K, B, shade=SH, w=W)
    b.label((W / 2, -0.15), f"{fr(A * K, B * K)}", pos="below")
    b.caption = "each part cut into 4"
