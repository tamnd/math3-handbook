"""S5, Chapter 6, fig:common-half-quarter. Three strips of the same length: (top) halves, one half shaded; (middle)
quarters, two quarters shaded, the same length as the half; (bottom) quarters, two shaded and one hatched, so 2/4 + 1/4
= 3/4.

Method: the strips are cut at k/2 and k/4 of the length; the program checks that 2/4 = 1/2 and 2/4 + 1/4 = 3/4.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, H = 6.4, 0.7
assert F(2, 4) == F(1, 2) and F(2, 4) + F(1, 4) == F(3, 4)


@figure("s5-common-half-quarter", size=(FULL, 2.0), alt="Three strips of the same length. One half is shaded in the first. Two quarters are shaded in the second, the same length. In the third, two quarters are shaded and one more quarter is hatched, three quarters in all.")
def half_quarter(c):
    kid(c)
    strip(c, 2, 1, at=(0, 0), length=L, h=H)
    strip(c, 4, 2, at=(0, -1.0), length=L, h=H)
    strip(c, 4, 2, at=(0, -2.0), length=L, h=H, hatched={2})
    for y, t in ((0, fr(1, 2)), (-1.0, fr(2, 4)), (-2.0, fr(2, 4) + "+" + fr(1, 4) + "=" + fr(3, 4))):
        c.label((L + 0.3, y + H / 2), t, pos="right")
