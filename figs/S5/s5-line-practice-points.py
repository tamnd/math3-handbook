"""S5, Chapter 2, fig:line-practice-points. Three number lines for the exercises: (a) from 0 to 1 in sixths with points
A at 1/6 and B at 5/6; (b) from 0 to 2 in thirds with C at 2/3 and D at 4/3; (c) from 0 to 1 in eighths with E at 3/8
and F at 7/8. Only the whole numbers are named.

Method: the points are Fractions on the ticks; the program checks the answers of the solutions.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

LINES = [(0, 1, 6, 7.2, {"A": F(1, 6), "B": F(5, 6)}),
         (0, 2, 3, 3.6, {"C": F(2, 3), "D": F(4, 3)}),
         (0, 1, 8, 7.2, {"E": F(3, 8), "F": F(7, 8)})]
assert all((v * n).denominator == 1 for _, _, n, _, pts in LINES for v in pts.values())


@figure("s5-line-practice-points", size=(FULL, 2.6), alt="Three number lines with lettered points. The first, from 0 to 1 in sixths, has A and B. The second, from 0 to 2 in thirds, has C and D. The third, from 0 to 1 in eighths, has E and F.")
def practice_points(c):
    kid(c)
    for row, (lo, hi, n, u, pts) in enumerate(LINES):
        y = -row * 1.3
        c.text((-0.6, y), f"({'abc'[row]})", pos="left")
        X = numline(c, lo, hi, n, y=y, unit=u, below="none")
        for name, v in pts.items():
            dot(c, X(v), y, label=name)
