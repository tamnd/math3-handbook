"""S5, Chapter 5, fig:same-hops. The number line from 0 to 1 in sevenths. A dot at 2/7, three hops of 1/7 each, and a
dot at 5/7 where the hops end.

Method: each hop is 1/7 of the unit; the program checks 2/7 + 3 x 1/7 = 5/7.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, fr, hop, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N, START, HOPS = 7, F(2, 7), 3
END = START + HOPS * F(1, N)
assert END == F(5, 7)


@figure("s5-same-hops", size=(FULL, 1.4), alt="A number line from 0 to 1 with a tick at each seventh. A dot sits at two sevenths. Three hops of one seventh each go to the right and end at a dot at five sevenths.")
def hops(c):
    kid(c)
    X = numline(c, 0, 1, N, unit=8.0)
    for i in range(HOPS):
        a = START + i * F(1, N)
        hop(c, X(a), X(a + F(1, N)), height=0.45, label=fr(1, N, big=False))
    dot(c, X(START))
    dot(c, X(END))
