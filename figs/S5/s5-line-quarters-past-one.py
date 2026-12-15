"""S5, Chapter 2, fig:line-quarters-past-one. The number line from 0 to 2 in quarters, with the fraction k/4 under
each tick, from 0/4 to 8/4, and hops of one quarter from 0 to 6/4.

Method: the ticks are at k/4 for k = 0 to 8; the program checks that 4/4 is at 1 and 8/4 is at 2.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, hop, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

U = 3.8
N, K = 4, 6
assert F(4, N) == 1 and F(8, N) == 2


@figure("s5-line-quarters-past-one", size=(FULL, 1.6), alt="A number line from 0 to 2 marked in quarters, with zero quarters to eight quarters under the ticks. Six hops of one quarter go from 0 to a dot at six quarters, past 1.")
def quarters_past_one(c):
    kid(c)
    X = numline(c, 0, 2, N, unit=U)
    for k in range(K):
        hop(c, X(F(k, N)), X(F(k + 1, N)), height=0.35)
    dot(c, X(F(K, N)), 0.0)
