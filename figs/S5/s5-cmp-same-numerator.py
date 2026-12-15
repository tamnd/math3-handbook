"""S5, Chapter 4, fig:cmp-same-numerator. Two strips of the same length with 3 parts shaded: (top) cut into 4 equal
parts, (bottom) cut into 8 equal parts, with the fractions 3/4 and 3/8 at the right.

Method: one quarter is twice one eighth, so the 3 shaded quarters are longer than the 3 shaded eighths; the program
checks 3/8 < 3/4.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

K = 3
L, H = 6.5, 0.7
assert F(K, 8) < F(K, 4) and F(1, 4) == 2 * F(1, 8)


@figure("s5-cmp-same-numerator", size=(FULL, 1.35), alt="Two strips of the same length, each with three parts shaded. The top strip is cut into four equal parts and is named three quarters. The bottom strip is cut into eight equal parts and is named three eighths.")
def same_numerator(c):
    kid(c)
    for row, n in enumerate((4, 8)):
        y = -row * 1.0
        strip(c, n, K, at=(0, y), length=L, h=H)
        c.label((L + 0.35, y + H / 2), fr(K, n), pos="right", size="large")
