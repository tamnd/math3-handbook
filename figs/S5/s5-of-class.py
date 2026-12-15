"""S5, Chapter 8, fig:of-class. 3/4 of a class is 18 children: a bar of 4 equal units with 3 shaded, 6 written in
each unit, a brace under the shaded units with 18 and a brace over the whole bar with 24.

Method: 3 units are 18, so 1 unit is 18 / 3 = 6 and 4 units are 24; the program checks that 3/4 of 24 is 18.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import bar_model, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

PART, K, N = 18, 3, 4
UNIT = PART // K
assert F(K, N) * (N * UNIT) == PART


@figure("s5-of-class", size=(WIDE, 1.5), alt="A bar of four equal parts with 6 in each. Three parts are shaded with a brace under them reading 18, and a brace over the whole bar reads 24.")
def of_class(c):
    kid(c)
    bar_model(c, [1] * N, labels=[str(UNIT)] * N, unit=1.1, h=0.75, shade=set(range(K)), total=str(N * UNIT),
              under=[(0, K, str(PART))])
