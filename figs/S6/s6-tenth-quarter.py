"""S6, Chapter 1, fig:tenth-quarter. Two hundred squares: (a) one quarter, the top left block of 5 by 5 cells, is
shaded, 25 cells, 0.25; (b) three quarters, three blocks of 5 by 5 cells, 75 cells, 0.75. A thick cross cuts each
square into 4 equal quarters.

Method: the square is cut into 10 by 10 cells by square(); the shaded cells are the blocks of rows 0..4 or 5..9 and
columns 0..4 or 5..9; the counts are checked with asserts.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid, square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TOP, BOT, L, R = range(0, 5), range(5, 10), range(0, 5), range(5, 10)


def block(rows, cols):
    return {(r, k) for r in rows for k in cols}


A = block(TOP, L)
B = A | block(TOP, R) | block(BOT, L)
assert len(A) == 25 and len(B) == 75 and dec(F(len(B), 100)) == "0.75"
W = 2.4


@figure("s6-tenth-quarter", size=(WIDE, 1.9), panels=2, share=False, alt="Two hundred squares cut into quarters: one quarter shaded is 25 cells, 0.25; three quarters shaded are 75 cells, 0.75.")
def quarter(a, b):
    for k, sh in ((a, A), (b, B)):
        kid(k)
        square(k, 10, 10, shade=sh, w=W)
        k.segment((W / 2, 0), (W / 2, W), color="ink", width=1.4)
        k.segment((0, W / 2), (W, W / 2), color="ink", width=1.4)
        k.caption = dec(F(len(sh), 100))
