"""S6, Chapter 1, fig:tenth-seven. Two hundred squares side by side: (a) 0.7, seven columns, 70 cells; (b) 0.07,
seven cells only.

Method: hundred_square() with n = 70 and n = 7; the assert checks that 70 hundredths are 7 tenths.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, hundred_square, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

assert F(70, 100) == F(7, 10)


@figure("s6-tenth-seven", size=(WIDE, 1.9), panels=2, share=False, alt="Two hundred squares: 0.7 with 7 columns shaded, and 0.07 with 7 cells shaded.")
def seven(a, b):
    for k, n in ((a, 70), (b, 7)):
        kid(k)
        hundred_square(k, n, w=2.4)
        k.caption = dec(F(n, 100))
