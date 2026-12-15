"""S5, Chapter 9, fig:mul-scaling. Bigger or smaller: three bars on the same scale, for 6, for 1/2 x 6 = 3 and for
3/2 x 6 = 9, each labelled at its right end; a dashed line marks the end of the bar of 6.

Method: the lengths are computed from the factors 1, 1/2, 3/2; the program checks the products.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, fr, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

BASE = 6
ROWS = [(F(1), "white"), (F(1, 2), LIGHT), (F(3, 2), SHADE)]
assert [f * BASE for f, _ in ROWS] == [6, 3, 9]
U, H, GAP = 0.8, 0.6, 1.0


def name(f):
    return "1" if f == 1 else fr(f)


@figure("s5-mul-scaling", size=(WIDE, 2.2), alt="Three bars on the same scale: a bar of 6 labelled 1 times 6; a shorter bar of 3 labelled one half times 6; a longer bar of 9 labelled three halves times 6. A dashed line marks the length 6.")
def scaling(c):
    kid(c)
    for i, (f, fill) in enumerate(ROWS):
        y = -i * GAP
        v = f * BASE
        rect(c, 0, y, float(v) * U, y + H, fill=fill)
        c.label((float(v) * U + 0.2, y + H / 2), name(f) + r" \times 6 = " + str(int(v)), pos="right")
    c.segment((BASE * U, H + 0.2), (BASE * U, -2 * GAP - 0.2), color="ink", width=0.6, dash="dashed")
