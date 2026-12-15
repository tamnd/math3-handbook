"""S5, Chapter 4, fig:cmp-order-line. The number line from 0 to 1 with a tick at each eighth, and dots at 3/8,
1/2, 5/8 and 3/4, each named with its own fraction.

Method: 1/2 = 4/8 and 3/4 = 6/8 sit on eighth ticks; the program checks the order 3/8 < 1/2 < 5/8 < 3/4.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, fr, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PTS = [F(3, 8), F(1, 2), F(5, 8), F(3, 4)]
assert PTS == sorted(PTS) and all((q * 8).denominator == 1 for q in PTS)


@figure("s5-cmp-order-line", size=(FULL, 1.4), alt="A number line from 0 to 1 with a tick at each eighth. Dots, from left to right: three eighths, one half, five eighths, three quarters.")
def order_line(c):
    kid(c)
    X = numline(c, 0, 1, 8, unit=8.0)
    for q in PTS:
        dot(c, X(q), 0.0, label=fr(q), pos="above")
