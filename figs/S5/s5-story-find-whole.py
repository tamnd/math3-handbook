"""S5, Chapter 11, fig:fst-find-whole. 2/3 of a class are girls, and there are 18 girls: a bar of 3 units, 2 shaded,
with 9 in each unit. A brace under the shaded units says 18; a brace over the bar says ?.

Method: 2 units are 18, so 1 unit is 9; the program checks 2/3 of 27 = 18.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, bar_model, fr, hatch, kid, rect, strip  # noqa: E402,F401

from mhb.figlib import FULL, WIDE, figure  # noqa: E402,F401

N, K, PART = 3, 2, 18
U = PART // K
assert F(K, N) * (U * N) == PART and U * N == 27


@figure("s5-story-find-whole", size=(WIDE, 1.7), alt="A bar of three equal units with the number 9 in each. The first two units are shaded, with a brace under them that says 18. A brace over the whole bar says question mark.")
def find_whole(c):
    kid(c)
    bar_model(c, [1] * N, labels=[str(U)] * N, at=(0, 0), unit=2.2, h=0.8, shade=set(range(K)), total="?",
              under=[(0, K, str(PART))])
