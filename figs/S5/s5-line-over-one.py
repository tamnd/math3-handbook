"""S5, Chapter 2, fig:line-over-one. The number line from 0 to 4 with no cuts inside a step: the fraction k/1 is under
the whole number k, for k = 0 to 4.

Method: the denominator 1 cuts each unit into 1 part, so the ticks are the whole numbers; the program checks k/1 = k.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

U = 1.8
assert all(F(k, 1) == k for k in range(5))


@figure("s5-line-over-one", size=(FULL, 1.3), alt="A number line from 0 to 4 with ticks at the whole numbers only. Under each whole number k is the fraction k over 1.")
def over_one(c):
    kid(c)
    numline(c, 0, 4, 1, unit=U)
