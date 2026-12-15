"""S5, Chapter 8, fig:of-hops. The number line from 0 to 2 in fifths, with three hops of 2/5 from 0: to 2/5, to 4/5,
and to 6/5. So 3 x 2/5 = 6/5.

Method: the hops start at 0 and each adds the Fraction 2/5; the program checks that they end at 6/5.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, fr, hop, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

STEP, TIMES = F(2, 5), 3
ENDS = [STEP * i for i in range(TIMES + 1)]
assert ENDS[-1] == F(6, 5)


@figure("s5-of-hops", size=(FULL, 1.5), alt="A number line from 0 to 2 marked in fifths, with three equal hops of two fifths from 0, landing at two fifths, four fifths and six fifths.")
def hops(c):
    kid(c)
    X = numline(c, 0, 2, 5, unit=3.4, above="none")
    for i in range(TIMES):
        hop(c, X(ENDS[i]), X(ENDS[i + 1]), height=0.55, label=fr(STEP))
    dot(c, X(ENDS[-1]), 0.0)
