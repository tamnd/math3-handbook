"""S5, Chapter 8, fig:of-third-bar. The bar model of 1/3 of 12: a bar for 12 cut into 3 equal units of 4, the first
unit shaded, a brace over the whole bar with 12 and a brace under the first unit with 4.

Method: the length of each unit is 12 / 3 = 4; the program checks that 3 units of 4 make 12.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import bar_model, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TOTAL, N = 12, 3
UNIT = TOTAL // N
assert N * UNIT == TOTAL


@figure("s5-of-third-bar", size=(WIDE, 1.5), alt="A bar for 12 cut into three equal parts. The first part is shaded, and a brace under it reads 4.")
def third_bar(c):
    kid(c)
    bar_model(c, [UNIT] * N, labels=[None] * N, unit=0.5, h=0.8, shade={0}, total=str(TOTAL),
              under=[(0, 1, str(UNIT))])
