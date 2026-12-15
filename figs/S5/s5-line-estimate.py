"""S5, Chapter 2, fig:line-estimate. A number line from 0 to 1 with only 0, 1/2 and 1 marked, and three points: A at
1/10 (near 0), B at 5/9 (near 1/2) and C at 7/8 (near 1).

Method: the program finds for each point the nearest of 0, 1/2 and 1, and checks that A, B and C are near 0, 1/2 and 1.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, fr, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

U = 8.0
PTS = {"A": F(1, 10), "B": F(5, 9), "C": F(7, 8)}
MARKS = [F(0), F(1, 2), F(1)]
assert [min(MARKS, key=lambda m: abs(m - v)) for v in PTS.values()] == MARKS


@figure("s5-line-estimate", size=(FULL, 1.3), alt="A number line from 0 to 1 with a tick at one half. Point A is close to 0, point B is a little to the right of one half, and point C is close to 1.")
def estimate(c):
    kid(c)
    X = numline(c, 0, 1, 2, unit=U, below="none")
    c.label((X(F(1, 2)), -0.2), fr(1, 2), pos="below", gap=1.0)
    for name, v in PTS.items():
        dot(c, X(v), 0.0, label=name)
