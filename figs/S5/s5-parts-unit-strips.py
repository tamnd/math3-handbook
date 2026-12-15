"""S5, Chapter 1, fig:parts-unit-strips. Six strips of the same length, cut into 1, 2, 3, 4, 6 and 8 equal parts. The
first part of each strip is shaded and has its unit fraction written in it.

Method: the strip in n parts has its cuts at k/n of the length; the program checks that the shaded part gets shorter
as n grows (1/2 > 1/3 > 1/4 > 1/6 > 1/8).
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

NS = (1, 2, 3, 4, 6, 8)
L, H = 7.2, 0.62
assert all(F(1, NS[i]) > F(1, NS[i + 1]) for i in range(len(NS) - 1))


@figure("s5-parts-unit-strips", size=(FULL, 3.0), alt="Six strips of the same length, cut into 1, 2, 3, 4, 6 and 8 equal parts. In each strip the first part is shaded and named: 1, one half, one third, one quarter, one sixth, one eighth.")
def unit_strips(c):
    kid(c)
    for row, n in enumerate(NS):
        y = -row * 0.8
        labels = ["1" if n == 1 else fr(1, n)] + [None] * (n - 1)
        strip(c, n, 1, at=(0, y), length=L, h=H, labels=labels)
