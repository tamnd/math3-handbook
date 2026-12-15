"""S5, Chapter 2, fig:line-jug-and-hour. Two measures as number lines: (a) a measuring jug of 1 litre with marks at
1/4, 1/2 and 3/4 litre, filled with water up to 3/4; (b) one hour as a line from 0 to 60 minutes, cut into quarters of
15 minutes, with the fraction of the hour under each tick and a dot at 1/4 hour.

Method: the marks of the jug are at k/4 of its height; the minutes of the hour line are 60 k / 4; the program checks
that each quarter of an hour is 15 minutes.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import SHADE, dot, fr, kid, numline, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

H, W = 2.4, 1.3
assert all(60 * F(k, 4) == 15 * k for k in range(5))


@figure("s5-line-jug-and-hour", size=(FULL, 2.2), panels=2, ratios=(1, 2.4), share=False, alt="Left: a measuring jug of one litre with marks at one quarter, one half and three quarters, filled with water to three quarters. Right: a line for one hour from 0 to 60 minutes, cut into quarters of 15 minutes, with a dot at one quarter of an hour.")
def jug_and_hour(a, b):
    kid(a)
    kid(b)
    rect(a, 0, 0, W, H * 0.75, fill=SHADE, width=0)
    a.path([(0, H + 0.2), (0, 0), (W, 0), (W, H + 0.2)], color="ink", width=1.1)
    for k in range(1, 5):
        y = H * k / 4
        a.segment((W - 0.3, y), (W, y), color="ink", width=0.8)
        a.label((W + 0.1, y), "1\\ \\text{L}" if k == 4 else fr(k, 4) + "\\ \\text{L}", pos="right", size="normalsize")
    a.caption = "a jug"
    X = numline(b, 0, 1, 4, unit=5.0)
    for k in range(5):
        b.text((X(F(k, 4)), 0.55), f"{15 * k} min", pos="above")
    dot(b, X(F(1, 4)), 0.0)
    b.caption = "one hour"
