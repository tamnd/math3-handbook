"""S5, Chapter 3, fig:equiv-same-point. Four number lines from 0 to 1, one over the other, in halves, quarters, sixths
and eighths. A dot on each line marks 1/2, 2/4, 3/6 and 4/8; the four dots are one over the other.

Method: the k-th line has denominator 2k and its dot at k/(2k); the program checks that all four are 1/2.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

U = 8.0
DENS = [2, 4, 6, 8]
PTS = [F(d // 2, d) for d in DENS]
assert all(p == F(1, 2) for p in PTS)
GAP = 1.25


@figure("s5-equiv-same-point", size=(FULL, 2.9), alt="Four number lines from 0 to 1, one over the other: in halves, in quarters, in sixths and in eighths. Each line has a dot at the middle: one half, two quarters, three sixths and four eighths. The four dots are one over the other.")
def same_point(c):
    kid(c)
    top = GAP * (len(DENS) - 1)
    for i, d in enumerate(DENS):
        y = top - i * GAP
        X = numline(c, 0, 1, d, y=y, unit=U, above="whole" if i == 0 else "none", small="normalsize")
        dot(c, X(PTS[i]), y)
