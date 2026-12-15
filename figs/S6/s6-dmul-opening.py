"""S6, Chapter 5, fig:dmul-opening. A garden bed of 0.6 m by 0.4 m in the corner of a square of 1 m by 1 m. The square
is cut into 10 x 10 cells of 0.1 m by 0.1 m; the bed covers 6 columns and 4 rows, 24 cells.

Method: area_grid() with 6 columns and 4 rows and no bands; the program checks 6 x 4 = 24 and 0.6 x 0.4 = 0.24.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid  # noqa: E402
from s6_dmul import area_grid  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B = F("0.6"), F("0.4")
assert dec(A * B) == "0.24" and int(A * 10) * int(B * 10) == 24
W = 2.6


@figure("s6-dmul-opening", size=(3.2, 2.6), alt="A square of 1 metre by 1 metre cut into 100 small squares. A shaded garden bed of 0.6 metres by 0.4 metres covers 24 small squares in the bottom left corner.")
def opening(c):
    kid(c)
    area_grid(c, int(A * 10), int(B * 10), w=W, bands=False)
    c.brace((float(A) * W, -0.1), (0, -0.1), dec(A) + r"\ \text{m}", size="normalsize")
    c.brace((-0.1, 0), (-0.1, float(B) * W), dec(B) + r"\ \text{m}", size="normalsize")
    c.brace((0, W + 0.1), (W, W + 0.1), r"1\ \text{m}", size="normalsize")
    c.brace((W + 0.1, W), (W + 0.1, 0), r"1\ \text{m}", size="normalsize")
