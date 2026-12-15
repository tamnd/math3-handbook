"""S6, Chapter 6, fig:ddiv-exchange. 5.2 shared by 4 with base ten pieces: (top) 5 ones and 2 tenths; (middle) one of
the ones is cut into 10 tenths, so there are 4 ones and 12 tenths; (bottom) 4 equal shares of 1 one and 3 tenths.

Method: 52 tenths = 5 ones + 2 tenths; after the cut, 4 ones and 12 tenths; each share is 4 / 4 = 1 one and
12 / 4 = 3 tenths, and 4 x 1.3 = 5.2.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid  # noqa: E402
from _s6_ddiv import pieces  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

ONES, TENTHS, N = 5, 2, 4
LEFT = ONES % N
O2, T2 = ONES - LEFT, TENTHS + 10 * LEFT
assert O2 % N == 0 and T2 % N == 0
SO, ST = O2 // N, T2 // N
assert N * (SO + F(ST, 10)) == ONES + F(TENTHS, 10)
U = 0.8


@figure("s6-ddiv-exchange", size=(FULL, 2.9), alt="Base ten pieces for 5.2: five squares and two rods. One square is cut into ten rods, giving four squares and twelve rods. These make four equal shares of one square and three rods.")
def exchange(c):
    kid(c)
    c.text((-0.3, 4.15), dec(F(ONES * 10 + TENTHS, 10)), pos="left", size="large")
    pieces(c, ONES, TENTHS, at=(0, 3.75), u=U, cut=(ONES - 1,))
    c.text((-0.3, 2.65), "4 ones, 12 tenths", pos="left", size="normalsize")
    pieces(c, O2, T2, at=(0, 2.25), u=U)
    c.text((-0.3, 0.75), "4 shares", pos="left", size="normalsize")
    x = 0.0
    for k in range(N):
        x = pieces(c, SO, ST, at=(x, 0.35), u=U, gap=0.08) + 0.45
        if k < N - 1:
            c.segment((x - 0.25, 0.2), (x - 0.25, 1.3), color="muted", width=0.6, dash="dashed")
    c.text((x, 0.75), "each " + dec(SO + F(ST, 10)), pos="right", size="normalsize")
