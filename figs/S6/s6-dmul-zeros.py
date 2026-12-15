"""S6, Chapter 5, fig:dmul-zeros. 0.2 x 0.4 on a hundred square: the first 2 columns and the bottom 4 rows. The cells
in both are shaded: 2 x 4 = 8 cells, 8 hundredths, which is 0.08 and needs a zero after the point.

Method: area_grid() with 2 columns and 4 rows; braces give the two sides. The program checks 0.2 x 0.4 = 0.08.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid  # noqa: E402
from s6_dmul import area_grid  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B = F("0.2"), F("0.4")
assert dec(A * B) == "0.08" and 2 * 4 == 8
W = 2.6


@figure("s6-dmul-zeros", size=(3.0, 2.7), alt="A hundred square. The first 2 columns are tinted and the bottom 4 rows are hatched. The 8 cells that are in both are shaded.")
def zeros(c):
    kid(c)
    area_grid(c, int(A * 10), int(B * 10), w=W)
    c.brace((float(A) * W, -0.1), (0, -0.1), dec(A), size="normalsize")
    c.brace((-0.1, 0), (-0.1, float(B) * W), dec(B), size="normalsize")
    c.brace((W + 0.1, W), (W + 0.1, 0), "1", size="normalsize")
