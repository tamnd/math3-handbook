"""S5, Chapter 6, fig:common-quarters-sixths. Three strips of the same length: (top) quarters with one quarter shaded,
(middle) sixths with one sixth hatched, (bottom) twelfths with 3 shaded and 2 hatched. One quarter is 3 twelfths and
one sixth is 2 twelfths, so 1/4 + 1/6 = 5/12.

Method: the strips are cut at k/4, k/6 and k/12; the program checks that each cut of the quarters and of the sixths
is also a cut of the twelfths, and the sum.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, H = 6.6, 0.65
twelfths = {F(k, 12) for k in range(13)}
assert {F(k, 4) for k in range(5)} <= twelfths and {F(k, 6) for k in range(7)} <= twelfths
assert F(1, 4) + F(1, 6) == F(5, 12)


@figure("s5-common-quarters-sixths", size=(FULL, 2.0), alt="Three strips of the same length. The first is in quarters with one quarter shaded. The second is in sixths with one sixth hatched. The third is in twelfths with 3 twelfths shaded and 2 hatched. Every cut of the first two strips is also a cut of the third.")
def quarters_sixths(c):
    kid(c)
    strip(c, 4, 1, at=(0, 0), length=L, h=H)
    strip(c, 6, 0, at=(0, -0.95), length=L, h=H, hatched={0})
    strip(c, 12, 3, at=(0, -1.9), length=L, h=H, hatched={3, 4})
    for y, t in ((0, fr(1, 4) + "=" + fr(3, 12)), (-0.95, fr(1, 6) + "=" + fr(2, 12)), (-1.9, fr(5, 12))):
        c.label((L + 0.3, y + H / 2), t, pos="right")
