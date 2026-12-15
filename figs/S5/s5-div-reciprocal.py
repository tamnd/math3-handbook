"""S5, Chapter 10, fig:fdiv-reciprocal. How many 3/4 are in 1: a number line from 0 to 1 1/2 in quarters; one full hop
of 3/4 from 0 to 3/4, labelled "1 hop", and a short hop from 3/4 to 1, labelled "1/3 hop" (one quarter is a third of
three quarters).

Method: 1 = 3/4 + 1/4 and 1/4 = (1/3) x 3/4, so 1 / (3/4) = 1 1/3 = 4/3; the program checks it.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import hop, kid, mixed, numline  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

D = F(3, 4)
assert 1 / D == F(4, 3) == 1 + F(1, 3) and F(1, 4) == F(1, 3) * D


@figure("s5-div-reciprocal", size=(WIDE, 1.3), alt="A number line from 0 to one and a half in quarters. A long hop goes from 0 to three quarters and is labelled one hop. A short hop goes from three quarters to 1 and is labelled one third of a hop.")
def reciprocal(c):
    kid(c)
    X = numline(c, 0, F(3, 2), 4, unit=6.0, below="none", above="none")
    for k in range(7):
        v = F(k, 4)
        c.label((X(v), -0.2), mixed(v) if v else "0", pos="below", gap=1.0)
    hop(c, X(0), X(D), height=0.7, label=r"1\ \text{hop}")
    hop(c, X(D), X(1), height=0.45, label=r"\frac{1}{3}\ \text{hop}")
