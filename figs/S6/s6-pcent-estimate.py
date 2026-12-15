"""S6, Chapter 9, fig:pcent-estimate. Four phone batteries, A to D, each a long box with a small knob on the right.
The shaded part of each box is the charge: A 50 %, B 25 %, C 90 %, D 70 %. There are no marks inside the boxes.

Method: each fill is a Fraction of the inner length; the boxes are drawn with rect(), the letters by c.text.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import SHADE, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

FILLS = {"A": F(1, 2), "B": F(1, 4), "C": F(9, 10), "D": F(7, 10)}
L, H = 3.0, 0.7


@figure("s6-pcent-estimate", size=(WIDE, 1.9), alt="Four battery boxes A to D, partly shaded: A half full, B a quarter full, C nearly full, D a bit less than three quarters full.")
def estimate(c):
    kid(c)
    for i, (k, f) in enumerate(FILLS.items()):
        x0 = 0.0 if i % 2 == 0 else L + 1.6
        y0 = 0.0 if i < 2 else -1.3
        rect(c, x0, y0, x0 + L, y0 + H, fill="white", width=1.0)
        rect(c, x0, y0, x0 + L * float(f), y0 + H, fill=SHADE, width=0.5)
        rect(c, x0 + L, y0 + 0.2, x0 + L + 0.15, y0 + H - 0.2, fill="white", width=1.0)
        c.text((x0 - 0.15, y0 + H / 2), k, pos="left")
