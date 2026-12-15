"""S6, Chapter 8, fig:metric-jug. A measuring jug that holds 1 L. On the right side there is a mark at each 100 mL,
with the numbers 200, 400, 600, 800 and 1000 mL; on the left side the same marks are numbered 0.2, 0.4, 0.6, 0.8 and
1 L. The water reaches 700 mL, which is 0.7 L.

Method: a mark at v mL sits at the height v/1000 of the jug; both labels of a mark come from the same v, the left one
with dec(v/1000), so the two scales agree.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import SHADE, dec, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

HJ, WJ = 3.2, 1.8
WATER = 700
assert WATER % 100 == 0


@figure("s6-metric-jug", size=(WIDE, 2.6), alt="A measuring jug with marks every 100 millilitres, numbered in millilitres on the right and in litres on the left. The water is at 700 millilitres, which is 0.7 litres.")
def jug(c):
    kid(c)
    h = HJ * WATER / 1000
    rect(c, 0, 0, WJ, h, fill=SHADE, width=0)
    c.path([(0, HJ + 0.3), (0, 0), (WJ, 0), (WJ, HJ + 0.3)], color="ink", width=1.1)
    for v in range(100, 1001, 100):
        y = HJ * v / 1000
        c.segment((0, y), (0.3, y), color="ink", width=0.7)
        c.segment((WJ - 0.3, y), (WJ, y), color="ink", width=0.7)
        if v % 200 == 0:
            c.label((-0.1, y), dec(F(v, 1000)) + r"\ \text{L}", pos="left", size="normalsize", gap=1.0)
            c.label((WJ + 0.1, y), str(v) + r"\ \text{mL}", pos="right", size="normalsize", gap=1.0)
