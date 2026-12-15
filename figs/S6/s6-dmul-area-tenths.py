"""S6, Chapter 5, fig:dmul-area-tenths. 0.3 x 0.7 on a hundred square: the first 3 columns (0.3 of the width) and the
bottom 7 rows (0.7 of the height). The cells in both are shaded: 3 x 7 = 21 cells, 0.21 of the square. The other
cells of the columns are tinted and the other cells of the rows are hatched.

Method: area_grid() with 3 columns and 7 rows; braces give the two sides. The program checks 0.3 x 0.7 = 0.21.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid  # noqa: E402
from s6_dmul import area_grid  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B = F("0.3"), F("0.7")
assert dec(A * B) == "0.21" and 3 * 7 == 21
W = 2.6


@figure("s6-dmul-area-tenths", size=(3.0, 2.7), alt="A hundred square. The first 3 columns are tinted and the bottom 7 rows are hatched. The 21 cells that are in both are shaded.")
def area_tenths(c):
    kid(c)
    area_grid(c, int(A * 10), int(B * 10), w=W)
    c.brace((float(A) * W, -0.1), (0, -0.1), dec(A), size="normalsize")
    c.brace((-0.1, 0), (-0.1, float(B) * W), dec(B), size="normalsize")
    c.brace((W + 0.1, W), (W + 0.1, 0), "1", size="normalsize")
