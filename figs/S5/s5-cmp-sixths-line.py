"""S5, Chapter 4, fig:cmp-sixths-line. The number line from 0 to 1 with a tick at each sixth, and dots at 1/6 and
5/6. The dot further to the right is the larger number.

Method: the ticks are at k/6 for k = 0 to 6; the dots sit at 1/6 and 5/6 of the unit, and the program checks 1/6 < 5/6.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

P, Q = F(1, 6), F(5, 6)
assert P < Q


@figure("s5-cmp-sixths-line", size=(FULL, 1.1), alt="A number line from 0 to 1 with a tick at each sixth, labelled zero sixths to six sixths. Dots sit at one sixth and at five sixths.")
def sixths_line(c):
    kid(c)
    X = numline(c, 0, 1, 6, unit=7.5)
    for v in (P, Q):
        dot(c, X(v), 0.0)
