"""S6, Chapter 2, fig:dpl-expanded. The number 2.345 taken apart in a place value chart: one row each for 2, 0.3, 0.04
and 0.005, a line, and their sum 2.345 in the last row. A plus sign stands on the left of the rows after the first.

Method: the parts are the digits of 2.345 times their place values (1, 1/10, 1/100, 1/1000) as Fractions; the program
checks that they add up to 2.345 and draws each with chart_digits().
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid, place_chart  # noqa: E402
from _s6_dpl import HEADS, chart_digits  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

N = F(2345, 1000)
DIGITS = [2, 3, 4, 5]
PARTS = [F(d, 10 ** i) for i, d in enumerate(DIGITS)]
assert sum(PARTS) == N and dec(N) == "2.345"
LEFT, RIGHT = 1, 3
CW, CH = 1.7, 0.62


@figure("s6-dpl-expanded", size=(WIDE, 2.5), alt="A place value chart with ones, tenths, hundredths and thousandths. Rows hold 2, 0.3, 0.04 and 0.005, with plus signs, and the last row holds their sum 2.345.")
def expanded(c):
    kid(c)
    heads = HEADS[4 - LEFT:4 + RIGHT]
    rows = [chart_digits(p, LEFT, RIGHT) for p in PARTS] + [chart_digits(N, LEFT, RIGHT)]
    xs = place_chart(c, heads, rows, cw=CW, ch=CH, point_after=LEFT - 1, head_size="small")
    top = (len(rows) + 1) * CH
    for r in range(1, len(PARTS)):
        c.label((xs[0] - 0.15, top - (r + 1.5) * CH), "+", pos="left")
    y = top - (len(PARTS) + 1) * CH
    c.segment((xs[0] - 0.5, y), (xs[-1], y), color="ink", width=1.6)
    for r, p in enumerate(PARTS):
        c.label((xs[-1] + 0.15, top - (r + 1.5) * CH), dec(p), pos="right", color="accent", size="normalsize")
