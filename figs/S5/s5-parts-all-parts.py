"""S5, Chapter 1, fig:parts-all-parts. Top: a strip cut into 6 equal parts, all shaded, each with 1/6 written in it.
Bottom: a strip of the same length, not cut, with 1 written in it. Six sixths make one whole.

Method: the program adds six copies of the Fraction 1/6 and checks that the sum is 1.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N = 6
L, H = 7.2, 0.75
assert sum([F(1, N)] * N) == 1


@figure("s5-parts-all-parts", size=(FULL, 1.3), alt="A strip cut into six equal parts, all shaded and each named one sixth, above a strip of the same length named 1.")
def all_parts(c):
    kid(c)
    strip(c, N, N, at=(0, 0), length=L, h=H, labels=[fr(1, N)] * N)
    strip(c, 1, 1, at=(0, -1.05), length=L, h=H, labels=["1"])
