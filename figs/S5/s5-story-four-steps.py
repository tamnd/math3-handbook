"""S5, Chapter 11, fig:fst-four-steps. 3/8 of 32 marbles: a bar of 8 equal units with the number 4 in each unit,
the first 3 units shaded. A brace over the bar says 32; a brace under the shaded units says ?.

Method: 32 / 8 = 4 in each unit; the program checks 3/8 of 32 = 12.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, bar_model, fr, hatch, kid, rect, strip  # noqa: E402,F401

from mhb.figlib import FULL, WIDE, figure  # noqa: E402,F401

N, K, WHOLE = 8, 3, 32
U = WHOLE // N
assert U * N == WHOLE and F(K, N) * WHOLE == 12


@figure("s5-story-four-steps", size=(FULL, 1.7), alt="A bar of eight equal units, each with the number 4 in it. A brace over the bar says 32. The first three units are shaded, with a brace under them that says question mark.")
def four_steps(c):
    kid(c)
    bar_model(c, [1] * N, labels=[str(U)] * N, at=(0, 0), unit=1.1, h=0.8, shade=set(range(K)), total=str(WHOLE),
              under=[(0, K, "?")])
