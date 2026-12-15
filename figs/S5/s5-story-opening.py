"""S5, Chapter 11, fig:fst-opening. Kim's stickers: a bar of 5 equal units, 2 shaded (the stickers she gives to Ben).
A brace under the shaded units says 12; a brace over the whole bar says ?.

Method: 2 units are 12, so 1 unit is 6 and 5 units are 30; the program checks 2/5 of 30 = 12.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, bar_model, fr, hatch, kid, rect, strip  # noqa: E402,F401

from mhb.figlib import FULL, WIDE, figure  # noqa: E402,F401

N, K, GIVEN = 5, 2, 12
WHOLE = GIVEN // K * N
assert F(K, N) * WHOLE == GIVEN and WHOLE == 30


@figure("s5-story-opening", size=(WIDE, 1.7), alt="A bar of five equal units. The first two units are shaded, with a brace under them that says 12. A brace over the whole bar says question mark.")
def opening(c):
    kid(c)
    bar_model(c, [1] * N, at=(0, 0), unit=1.3, h=0.8, shade=set(range(K)), total="?", under=[(0, K, str(GIVEN))])
