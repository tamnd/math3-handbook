"""S5, Chapter 9, fig:mul-whole-mixed. 3 x 2 1/4 on a number line from 0 to 7 in quarters: three hops of 2 1/4 land at
2 1/4, 4 1/2 and 6 3/4.

Method: the landing points are k x 9/4 for k = 1, 2, 3; the program computes them and checks 3 x 2 1/4 = 6 3/4.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, hop, kid, mixed, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

STEP, N = F(9, 4), 3
lands = [k * STEP for k in range(1, N + 1)]
assert lands[-1] == F(27, 4) == 6 + F(3, 4)


@figure("s5-mul-whole-mixed", size=(FULL, 1.5), alt="A number line from 0 to 7 with a tick at each quarter. Three hops of two and one quarter from 0 land at two and a quarter, four and a half, and six and three quarters.")
def whole_mixed(c):
    kid(c)
    X = numline(c, 0, 7, 4, unit=2.0, below="none", above="none")
    for k in range(8):
        c.label((X(k), -0.2), str(k), pos="below", gap=1.0)
    prev = F(0)
    for v in lands:
        hop(c, X(prev), X(v), height=0.7, label=mixed(STEP))
        dot(c, X(v))
        c.label((X(v), -0.9), mixed(v), pos="below", color="accent")
        prev = v
