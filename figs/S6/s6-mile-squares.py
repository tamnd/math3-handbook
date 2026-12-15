"""S6, milestone check, fig:s6-mile-squares. Two hundred squares for question 1. (a) 4 full columns and 7 more cells
are shaded: 0.47. (b) 6 cells are shaded: 0.06.

Method: hundred_square(47) and hundred_square(6); the asserts check the decimals with dec().
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, hundred_square, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B = 47, 6
assert dec(F(A, 100)) == "0.47" and dec(F(B, 100)) == "0.06"
W, GAP = 2.0, 0.9


@figure("s6-mile-squares", size=(WIDE, 2.1), alt="Two hundred squares. The first has 4 full columns and 7 more cells shaded. The second has 6 cells shaded.")
def squares(c):
    kid(c)
    hundred_square(c, A, w=W)
    hundred_square(c, B, at=(W + GAP, 0.0), w=W)
    c.text((W / 2, -0.1), "(a)", pos="below")
    c.text((W + GAP + W / 2, -0.1), "(b)", pos="below")
