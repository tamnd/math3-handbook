"""S5, Chapter 2, fig:line-thirds-to-three. The number line from 0 to 3 in thirds, with the whole numbers over their
ticks and the fractions k/3 under every tick: 3/3 sits under 1, 6/3 under 2 and 9/3 under 3.

Method: the ticks are at k/3; the program checks that 3k/3 = k for k = 1, 2, 3.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, numline, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

U = 2.6
N = 3
assert all(F(N * k, N) == k for k in (1, 2, 3))


@figure("s5-line-thirds-to-three", size=(FULL, 1.5), alt="A number line from 0 to 3 marked in thirds. The whole numbers 0, 1, 2 and 3 are over the line. Under the line are zero thirds to nine thirds; three thirds is under 1, six thirds under 2 and nine thirds under 3, each in a box.")
def thirds_to_three(c):
    kid(c)
    X = numline(c, 0, 3, N, unit=U)
    for k in (1, 2, 3):
        x = X(k)
        rect(c, x - 0.3, -1.25, x + 0.3, -0.22, fill=None, color="accent", width=0.8)
