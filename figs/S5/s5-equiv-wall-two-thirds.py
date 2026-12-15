"""S5, Chapter 3, fig:equiv-wall-two-thirds. Four rows of the fraction wall, in thirds, sixths, ninths and twelfths,
with 2/3, 4/6, 6/9 and 8/12 shaded. A dashed line shows that all four end at the same place.

Method: row n shades 2n/3 bricks; the program checks that 2n/3 is a whole number and that (2n/3)/n = 2/3.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, H = 7.5, 0.6
ROWS = [3, 6, 9, 12]
SH = {n: 2 * n // 3 for n in ROWS}
assert all((2 * n) % 3 == 0 and F(SH[n], n) == F(2, 3) for n in ROWS)


@figure("s5-equiv-wall-two-thirds", size=(FULL, 2.9), alt="Four rows of the same length: in 3, 6, 9 and 12 equal bricks. In each row the bricks are shaded from the left up to two thirds of the row: 2 of 3, 4 of 6, 6 of 9 and 8 of 12. A dashed line at two thirds goes down through all four rows.")
def wall_two_thirds(c):
    kid(c)
    for i, n in enumerate(ROWS):
        y = (len(ROWS) - 1 - i) * H
        strip(c, n, shade=SH[n], at=(0, y), length=L, h=H)
        c.label((L + 0.3, y + H / 2), fr(SH[n], n), pos="right")
    x = float(F(2, 3)) * L
    c.segment((x, -0.3), (x, len(ROWS) * H + 0.3), color="accent", width=0.9, dash="dashed")
