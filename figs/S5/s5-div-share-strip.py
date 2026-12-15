"""S5, Chapter 10, fig:fdiv-share-strip. 3/4 shared by 3 children: a strip cut into quarters with 3 shaded; a brace
under each shaded quarter names a child (Kim, Ben, Lan).

Method: 3 quarters shared by 3 give 1 quarter each; the program checks (3/4) / 3 = 1/4.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, strip  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

L, H = 7.0, 0.8
NAMES = ["Kim", "Ben", "Lan"]
assert F(3, 4) / len(NAMES) == F(1, 4)


@figure("s5-div-share-strip", size=(WIDE, 1.3), alt="A strip cut into four quarters with three shaded. Under the three shaded quarters, braces read Kim, Ben and Lan.")
def share_strip(c):
    kid(c)
    xs = strip(c, 4, 3, length=L, h=H, labels="unit")
    for i, n in enumerate(NAMES):
        c.brace((xs[i + 1], -0.1), (xs[i], -0.1), r"\text{" + n + "}")
