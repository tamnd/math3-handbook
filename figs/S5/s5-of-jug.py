"""S5, Chapter 8, fig:of-jug. A measuring jug of 1 litre = 1000 ml with marks at 250, 500, 750 and 1000 ml. The water
reaches the mark of 750 ml: three quarters of a litre.

Method: one quarter of 1000 ml is 250 ml; the marks are at k x 250 ml, and the water is at 3 x 250 = 750 ml.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import SHADE, kid, rect  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

ML, N, K = 1000, 4, 3
assert F(K, N) * ML == 750
W, HGT = 1.3, 2.8


@figure("s5-of-jug", size=(HALF, 2.4), alt="A measuring jug with marks at 250, 500, 750 and 1000 millilitres. The water reaches the mark of 750 millilitres.")
def jug(c):
    kid(c, "normalsize")
    rect(c, 0, 0, W, HGT * K / N, fill=SHADE, color="ink", width=0.0)
    c.path([(0, HGT + 0.25), (0, 0), (W, 0), (W, HGT + 0.25)], color="ink", width=1.2)
    for k in range(1, N + 1):
        y = HGT * k / N
        c.segment((W - 0.35, y), (W, y), color="ink", width=0.8)
        c.text((W + 0.12, y), f"{k * ML // N} ml", pos="right")
