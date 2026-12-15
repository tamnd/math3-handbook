"""S6, Chapter 1, fig:tenth-strip. Two strips of the same length, each one whole cut into 10 equal parts. In the top
strip 1 part is shaded: one tenth, 0.1. In the bottom strip 3 parts are shaded: three tenths, 0.3.

Method: the strips come from strip() with n = 10; the labels on the right are dec(k/10) for the shaded count k.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, fr, kid, strip  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

SHADED = (1, 3)
L = 7.0


@figure("s6-tenth-strip", size=(WIDE, 1.5), alt="Two strips, each cut into 10 equal parts. The first has 1 part shaded, labelled one tenth, 0.1. The second has 3 parts shaded, labelled three tenths, 0.3.")
def tenth_strip(c):
    kid(c)
    for i, k in enumerate(SHADED):
        y = -1.2 * i
        strip(c, 10, k, at=(0, y), length=L, h=0.7)
        c.label((L + 0.3, y + 0.35), fr(k, 10) + " = " + dec(F(k, 10)), pos="right")
