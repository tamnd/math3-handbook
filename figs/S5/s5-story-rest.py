"""S5, Chapter 11, fig:fst-rest. 3/7 of the beads are red and the other 28 are blue: a bar of 7 units, 3 shaded. A
brace under the 4 white units says 28; a brace over the bar says ?.

Method: 4 units are 28, so 1 unit is 7 and 7 units are 49; the program checks 4/7 of 49 = 28.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, bar_model, fr, hatch, kid, rect, strip  # noqa: E402,F401

from mhb.figlib import FULL, WIDE, figure  # noqa: E402,F401

N, K, REST = 7, 3, 28
U = REST // (N - K)
assert F(N - K, N) * (U * N) == REST and U * N == 49


@figure("s5-story-rest", size=(FULL, 1.7), alt="A bar of seven equal units. The first three units are shaded. A brace under the other four units says 28. A brace over the whole bar says question mark.")
def rest(c):
    kid(c)
    bar_model(c, [1] * N, at=(0, 0), unit=1.2, h=0.8, shade=set(range(K)), total="?", under=[(K, N, str(REST))])
