"""S6, Chapter 5, fig:dmul-area-big. 1.2 x 0.4 on two hundred squares side by side: the first 12 columns (a whole and
2 tenths) and the bottom 4 rows. The cells in both are shaded: 12 x 4 = 48 cells of one hundredth, 0.48.

Method: area_grid() with 2 squares, 12 columns and 4 rows; the program checks 12 x 4 = 48 and 1.2 x 0.4 = 0.48.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid  # noqa: E402
from s6_dmul import area_grid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B = F("1.2"), F("0.4")
assert dec(A * B) == "0.48" and 12 * 4 == 48
W = 2.0


@figure("s6-dmul-area-big", size=(WIDE, 2.4), alt="Two hundred squares side by side. The first 12 columns are tinted and the bottom 4 rows are hatched. The 48 cells that are in both are shaded.")
def area_big(c):
    kid(c)
    area_grid(c, int(A * 10), int(B * 10), squares=2, w=W)
    c.brace((float(A) * W, -0.1), (0, -0.1), dec(A), size="normalsize")
    c.brace((-0.1, 0), (-0.1, float(B) * W), dec(B), size="normalsize")
