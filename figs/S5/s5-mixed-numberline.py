"""S5, Chapter 7, fig:mixed-numberline. A number line from 0 to 3 in quarters. Under each tick, the quarters as a
fraction; over the points 1 3/4 and 2 1/2, the mixed number. A point has two names.

Method: the program checks 7/4 = 1 3/4 and 10/4 = 2 1/2 = 2 2/4, and puts the dots at those numbers.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, kid, mixed, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

P = [F(7, 4), F(10, 4)]
assert P[0] == 1 + F(3, 4) and P[1] == 2 + F(1, 2) == 2 + F(2, 4)


@figure("s5-mixed-numberline", size=(FULL, 1.7), alt="A number line from 0 to 3 with a tick at each quarter. Under the ticks: 0 quarters, 1 quarter, and so on up to 12 quarters. Two points are marked: seven quarters, named one and three quarters, and ten quarters, named two and a half.")
def numberline(c):
    kid(c, "normalsize")
    X = numline(c, 0, 3, 4, unit=2.4, below="frac", size="normalsize")
    for v in P:
        dot(c, X(v), 0.0)
        c.label((X(v), 0.45), mixed(v), pos="above", color="accent", size="large")
