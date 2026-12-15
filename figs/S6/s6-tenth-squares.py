"""S6, Chapter 1, fig:tenth-squares. Three hundred squares, each one whole cut into 100 equal cells: (a) 1 cell
shaded, one hundredth, 0.01; (b) one column of 10 cells shaded, one tenth, 0.1; (c) 3 columns and 5 cells shaded,
0.35.

Method: hundred_square() shades n cells down the columns from the left, so n = 1, 10 and 35. The captions use dec(n/100).
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, hundred_square, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N = (1, 10, 35)
assert [dec(F(n, 100)) for n in N] == ["0.01", "0.1", "0.35"]


@figure("s6-tenth-squares", size=(FULL, 1.9), panels=3, share=False, alt="Three hundred squares: one with 1 cell shaded, 0.01; one with a column of 10 cells shaded, 0.1; one with 3 columns and 5 cells shaded, 0.35.")
def squares(a, b, c):
    for k, n in zip((a, b, c), N):
        kid(k)
        hundred_square(k, n, w=2.4)
        k.caption = dec(F(n, 100))
