"""S5, Chapter 2, fig:line-count-steps. The number line from 0 to 1 in fifths. Three hops of one fifth go from 0 to
the point 3/5; the hops are numbered 1, 2, 3.

Method: the point is 3 steps of 1/5 from 0; the program adds the steps as Fractions and checks the sum 3/5.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, hop, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

U = 7.5
N, K = 5, 3
assert sum([F(1, N)] * K) == F(K, N)


@figure("s5-line-count-steps", size=(FULL, 1.6), alt="A number line from 0 to 1 in fifths. Three hops of one fifth, numbered 1, 2 and 3, go from 0 to a dot at three fifths.")
def count_steps(c):
    kid(c)
    X = numline(c, 0, 1, N, unit=U)
    for k in range(K):
        hop(c, X(F(k, N)), X(F(k + 1, N)), height=0.45, label=str(k + 1))
    dot(c, X(F(K, N)), 0.0)
