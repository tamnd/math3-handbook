"""S5, Chapter 8, fig:of-two-thirds-bar. The bar model of 2/3 of 12: a bar for 12 cut into 3 equal units, each with 4
written in it; the first two units are shaded, and a brace under them reads 8.

Method: one unit is 12 / 3 = 4, and two units are 2 x 4 = 8; the program checks it with Fractions.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import bar_model, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TOTAL, N, K = 12, 3, 2
UNIT = TOTAL // N
assert F(K, N) * TOTAL == K * UNIT == 8


@figure("s5-of-two-thirds-bar", size=(WIDE, 1.5), alt="A bar for 12 cut into three equal parts with 4 in each. The first two parts are shaded, and a brace under them reads 8.")
def two_thirds_bar(c):
    kid(c)
    bar_model(c, [UNIT] * N, labels=[str(UNIT)] * N, unit=0.5, h=0.8, shade={0, 1}, total=str(TOTAL),
              under=[(0, K, str(K * UNIT))])
