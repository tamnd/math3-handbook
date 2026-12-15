"""S4, Chapter 11, fig:s4-est4-round-up. Rounding both numbers up gives too much, and rounding both down gives too
little: (a) the rectangle 46 by 25 fits inside 50 by 30, so 1500 is more than 46 x 25; (b) the rectangle 40 by 20
fits inside 46 by 25, so 800 is less than 46 x 25.

Method: the rectangles share their lower left corner, with one unit as 0.04 in; the code checks
800 < 46 x 25 = 1150 < 1500.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_est4 import FILL, LIGHT, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

assert 40 * 20 < 46 * 25 == 1150 < 50 * 30
U = 0.04


@figure("s4-est4-round-up", size=(FULL, 1.8), panels=2, ratios=(1, 1), share=True, alt="Two pictures. In the first, a rectangle 46 by 25 sits inside a dashed rectangle 50 by 30, which is 1500. In the second, a rectangle 40 by 20, which is 800, sits inside the rectangle 46 by 25.")
def round_up(a, b):
    kid(a)
    rect(a, 0, 0, 50 * U, 30 * U, fill="white", dash="dashed", width=0.7)
    rect(a, 0, 0, 46 * U, 25 * U, fill=FILL, label="46 \\times 25", size="small")
    a.label((25 * U, 27.5 * U), "50 \\times 30 = 1500", pos="center", size="small")
    a.caption = "both up: too much"
    kid(b)
    rect(b, 0, 0, 46 * U, 25 * U, fill=LIGHT, width=0.8)
    rect(b, 0, 0, 40 * U, 20 * U, fill=FILL, label="40 \\times 20 = 800", size="small")
    b.label((23 * U, 22.5 * U), "46 \\times 25", pos="center", size="small")
    b.caption = "both down: too little"
