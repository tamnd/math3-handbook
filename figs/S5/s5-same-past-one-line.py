"""S5, Chapter 5, fig:same-past-one-line. The number line from 0 to 2 in eighths. A hop from 0 to 5/8, then a hop of
6/8 from 5/8 to 11/8, which is past 1. A dot at 11/8.

Method: the second hop is 6 steps of 1/8; the program checks 5/8 + 6/8 = 11/8 and 1 < 11/8 < 2.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, fr, hop, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A, B = F(5, 8), F(6, 8)
assert A + B == F(11, 8) and 1 < A + B < 2


@figure("s5-same-past-one-line", size=(FULL, 1.6), alt="A number line from 0 to 2 with a tick at each eighth. A hop of five eighths goes from 0 to five eighths. A second hop of six eighths goes from five eighths to eleven eighths, past 1. A dot sits at eleven eighths.")
def past_one_line(c):
    kid(c)
    X = numline(c, 0, 2, 8, unit=6.0, small="normalsize")
    hop(c, X(0), X(A), height=0.55, label=fr(A.numerator, 8))
    hop(c, X(A), X(A + B), height=0.75, label=fr(6, 8))
    dot(c, X(A + B))
