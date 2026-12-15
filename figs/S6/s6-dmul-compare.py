"""S6, Chapter 5, fig:dmul-compare. 8 times three numbers on a number line from 0 to 13: 8 x 0.5 = 4 (less than 8),
8 x 1 = 8 (the same) and 8 x 1.5 = 12 (more than 8). A dot marks each product, and arrows from 0 show the three
lengths.

Method: dnumline() with a tick at each whole number; the products are Fractions, and the program checks that the
product is less than 8, equal to 8 or more than 8 when the other number is less than 1, equal to 1 or more than 1.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, dnumline, dot, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

N = 8
MS = [F("0.5"), F(1), F("1.5")]
for m in MS:
    assert (N * m < N) == (m < 1) and (N * m > N) == (m > 1)


@figure("s6-dmul-compare", size=(WIDE, 1.9), alt="A number line from 0 to 13. Three arrows start at 0. The first ends at 4 and is 8 times 0.5. The second ends at 8 and is 8 times 1. The third ends at 12 and is 8 times 1.5.")
def compare(c):
    kid(c)
    X = dnumline(c, 0, 13, "1", unit=0.62)
    for i, m in enumerate(MS):
        y = 0.45 + 0.42 * i
        c.path([(X(0), y), (X(N * m), y)], color="accent", width=1.0, arrow="->")
        c.label((X(N * m), y), r"8 \times " + dec(m) + " = " + dec(N * m), pos="right", size="normalsize")
        dot(c, X(N * m), 0.0)
