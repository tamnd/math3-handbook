"""S5, Chapter 2, fig:line-place-three-fifths. Three steps to put 3/5 on a number line: (1) the line with 0 and 1 only,
(2) the unit segment cut into 5 equal steps, (3) 3 steps counted from 0 and a dot at 3/5.

Method: the cuts are at k/5 of the unit; the program checks that the dot is at 3/5.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, fr, hop, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

U = 6.5
N, K = 5, 3


@figure("s5-line-place-three-fifths", size=(FULL, 3.0), alt="Three copies of a number line from 0 to 1. The first has only 0 and 1. The second is cut into five equal steps. The third has three hops from 0 and a dot at three fifths.")
def place(c):
    kid(c)
    for row in range(3):
        y = -row * 1.25
        c.text((-0.6, y), f"{row + 1}.", pos="left")
        X = numline(c, 0, 1, 1 if row == 0 else N, y=y, unit=U, below="none")
        if row == 2:
            for k in range(K):
                hop(c, X(F(k, N)), X(F(k + 1, N)), y=y, height=0.3)
            dot(c, X(F(K, N)), y)
            c.label((X(F(K, N)), y - 0.2), fr(K, N), pos="below", gap=1.0)
