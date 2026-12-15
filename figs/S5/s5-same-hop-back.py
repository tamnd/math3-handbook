"""S5, Chapter 5, fig:same-hop-back. The number line from 0 to 1 in eighths. A dot at 7/8, three hops of 1/8 each to
the left, and a dot at 4/8 where the hops end.

Method: each hop back is 1/8 of the unit; the program checks 7/8 - 3 x 1/8 = 4/8.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, fr, hop, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N, START, HOPS = 8, F(7, 8), 3
END = START - HOPS * F(1, N)
assert END == F(4, 8)


@figure("s5-same-hop-back", size=(FULL, 1.4), alt="A number line from 0 to 1 with a tick at each eighth. A dot sits at seven eighths. Three hops of one eighth each go to the left and end at a dot at four eighths.")
def hop_back(c):
    kid(c)
    X = numline(c, 0, 1, N, unit=8.0)
    for i in range(HOPS):
        a = START - i * F(1, N)
        hop(c, X(a), X(a - F(1, N)), height=0.45, label=fr(1, N, big=False))
    dot(c, X(START))
    dot(c, X(END))
