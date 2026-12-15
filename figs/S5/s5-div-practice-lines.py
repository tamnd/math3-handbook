"""S5, Chapter 10, fig:fdiv-practice-lines. Number lines for the exercises: (a) 0 to 2 in fifths with 5 hops of 2/5;
(b) 0 to 2 in quarters with 2 hops of 3/4 and a short hop of 1/2 (2/3 of a hop) to 2.

Method: (a) 2 / (2/5) = 5; (b) 2 / (3/4) = 8/3 = 2 2/3; the program checks both and the landing points.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import hop, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

assert F(2) / F(2, 5) == 5 and F(2) / F(3, 4) == F(8, 3) == 2 + F(2, 3)
assert 2 * F(3, 4) + F(1, 2) == 2


@figure("s5-div-practice-lines", size=(FULL, 2.4), panels=2, cols=1, alt="Two number lines from 0 to 2. Top: in fifths, with five equal hops of two fifths from 0 to 2. Bottom: in quarters, with two hops of three quarters and then a short hop from one and a half to 2.")
def practice_lines(a, b):
    for k in (a, b):
        kid(k)
        k.caption = ""
    X = numline(a, 0, 2, 5, unit=5.0, below="frac", above="none", small="normalsize")
    for k in range(5):
        hop(a, X(k * F(2, 5)), X((k + 1) * F(2, 5)), height=0.5)
    Y = numline(b, 0, 2, 4, unit=5.0, below="frac", above="none", small="normalsize")
    hop(b, Y(0), Y(F(3, 4)), height=0.6)
    hop(b, Y(F(3, 4)), Y(F(3, 2)), height=0.6)
    hop(b, Y(F(3, 2)), Y(2), height=0.4)
