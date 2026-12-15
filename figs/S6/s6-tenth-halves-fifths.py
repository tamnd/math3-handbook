"""S6, Chapter 1, fig:tenth-halves-fifths. Four strips of the same length. (1) halves with 1 shaded; (2) tenths with 5
shaded; (3) fifths with 2 shaded; (4) tenths with 4 shaded. So 1/2 = 5/10 = 0.5 and 2/5 = 4/10 = 0.4.

Method: strip() for n = 2, 10, 5, 10; the assert checks the two equalities with Fractions.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, fr, kid, strip  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

ROWS = [(2, 1), (10, 5), (5, 2), (10, 4)]
assert F(1, 2) == F(5, 10) and F(2, 5) == F(4, 10)
L = 6.5


@figure("s6-tenth-halves-fifths", size=(WIDE, 2.5), alt="Four strips: one half shaded above five tenths shaded, both 0.5; two fifths shaded above four tenths shaded, both 0.4.")
def halves_fifths(c):
    kid(c)
    y = 0.0
    for i, (n, k) in enumerate(ROWS):
        strip(c, n, k, at=(0, y), length=L, h=0.55)
        lab = fr(k, n)
        if n == 10:
            lab += " = " + dec(F(k, n))
        c.label((L + 0.25, y + 0.27), lab, pos="right", size="normalsize")
        y -= 0.7 if i % 2 == 0 else 1.05
