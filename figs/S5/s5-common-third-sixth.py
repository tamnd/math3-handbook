"""S5, Chapter 6, fig:common-third-sixth. The number line from 0 to 1 with a tick at each sixth. A hop of 1/3 (two
sixths) from 0 and a hop of 1/6 after it land at 3/6, which is 1/2.

Method: the hops are Fractions; the program checks that 1/3 = 2/6 and 2/6 + 1/6 = 3/6 = 1/2.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, fr, hop, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

assert F(1, 3) == F(2, 6) and F(2, 6) + F(1, 6) == F(1, 2)


@figure("s5-common-third-sixth", size=(FULL, 1.6), alt="A number line from 0 to 1 marked in sixths. A hop of one third, which covers two sixths, then a hop of one sixth, land at three sixths, the same point as one half.")
def third_sixth(c):
    kid(c)
    X = numline(c, 0, 1, 6, unit=8.0, below="frac")
    hop(c, X(0), X(F(1, 3)), height=0.55, label=fr(1, 3))
    hop(c, X(F(1, 3)), X(F(1, 2)), height=0.45, label=fr(1, 6))
    dot(c, X(F(1, 2)), 0.0)
