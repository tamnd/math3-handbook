"""S5, Chapter 2, fig:line-unit-segment. Three number lines from 0 to 1, drawn with the same unit: (a) the unit
segment from 0 to 1 is thick, (b) it is cut into 2 equal parts, (c) it is cut into 3 equal parts. Each tick has its
fraction under it.

Method: the ticks of the line in n parts are at k/n of the unit; the program checks that the steps are equal.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

U = 7.0


@figure("s5-line-unit-segment", size=(FULL, 2.6), alt="Three number lines from 0 to 1. On the first, the segment from 0 to 1 is thick. The second has a tick at one half. The third has ticks at one third and two thirds.")
def unit_segment(c):
    kid(c)
    for row, n in enumerate((1, 2, 3)):
        y = -row * 1.35
        X = numline(c, 0, 1, n, y=y, unit=U, below="frac" if n > 1 else "none")
        steps = [X(F(k + 1, n)) - X(F(k, n)) for k in range(n)]
        assert max(steps) - min(steps) < 1e-9
        if n == 1:
            c.segment((X(0), y), (X(1), y), color="accent", width=3.0)
