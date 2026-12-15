"""S5, Chapter 3, fig:equiv-practice-lines. Two number lines from 0 to 1, one over the other: fifths on top with their
fractions, tenths below with no names. Four boxes P, Q, R and S mark the tenths 2/10, 5/10, 6/10 and 10/10.

Method: the boxes sit at the given tenths; the program checks which of them is also a whole number of fifths (all but
5/10).
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, numline, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

U = 8.5
BOX = {"P": F(2, 10), "Q": F(5, 10), "R": F(6, 10), "S": F(10, 10)}
assert [(v * 5).denominator == 1 for v in BOX.values()] == [True, False, True, True]


@figure("s5-equiv-practice-lines", size=(FULL, 2.7), alt="Two number lines from 0 to 1. The top line is marked in fifths, with the fractions zero fifths to five fifths under its ticks. The bottom line is marked in tenths with no names; four boxes P, Q, R and S are under the ticks of two tenths, five tenths, six tenths and ten tenths.")
def practice_lines(c):
    kid(c)
    numline(c, 0, 1, 5, y=1.6, unit=U)
    X = numline(c, 0, 1, 10, y=0.0, unit=U, below="none", above="none")
    for name, v in BOX.items():
        x = X(v)
        rect(c, x - 0.3, -0.95, x + 0.3, -0.3, fill="white", width=0.8)
        c.text((x, -0.62), name, pos="center")
