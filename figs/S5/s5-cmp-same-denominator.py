"""S5, Chapter 4, fig:cmp-same-denominator. Two strips of the same length, each cut into 5 equal parts: (top) 2 parts
shaded, (bottom) 4 parts shaded, with the fractions 2/5 and 4/5 at the right.

Method: the parts of both strips have the same size, 1/5 of the length; the program checks 2/5 < 4/5.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N = 5
TOP, BOTTOM = 2, 4
L, H = 6.5, 0.7
assert F(TOP, N) < F(BOTTOM, N)


@figure("s5-cmp-same-denominator", size=(FULL, 1.35), alt="Two strips of the same length, each cut into five equal parts. The top strip has two parts shaded and is named two fifths. The bottom strip has four parts shaded and is named four fifths.")
def same_denominator(c):
    kid(c)
    for row, k in enumerate((TOP, BOTTOM)):
        y = -row * 1.0
        strip(c, N, k, at=(0, y), length=L, h=H)
        c.label((L + 0.35, y + H / 2), fr(k, N), pos="right", size="large")
