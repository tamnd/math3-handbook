"""S6, Chapter 2, fig:dpl-chart. A place value chart from hundreds to thousandths with the numbers 2.345 and 306.07.
Arrows over the headings go from each place to the place on its left, each with the label "x 10": a place is worth
10 of the place on its right.

Method: the digits of each row come from chart_digits(), so they are the digits of dec() of the number; the arrows are
hop() between the centres of neighbouring headings.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import hop, kid, place_chart  # noqa: E402
from _s6_dpl import HEADS, chart_digits  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

LEFT, RIGHT = 3, 3
NUMS = [F(2345, 1000), F(30607, 100)]
CW, CH = 1.6, 0.7


@figure("s6-dpl-chart", size=(WIDE, 2.2), alt="A place value chart with the columns hundreds, tens, ones, tenths, hundredths and thousandths, and a point after the ones. The rows hold 2.345 and 306.07. Arrows over the headings say that each place is 10 times the place on its right.")
def chart(c):
    kid(c)
    heads = HEADS[4 - LEFT:4 + RIGHT]
    rows = [chart_digits(v, LEFT, RIGHT) for v in NUMS]
    assert rows[0] == ["", "", "2", "3", "4", "5"] and rows[1] == ["3", "0", "6", "0", "7", ""]
    xs = place_chart(c, heads, rows, cw=CW, ch=CH, point_after=LEFT - 1, head_size="footnotesize")
    top = (len(rows) + 1) * CH
    for j in range(len(heads) - 1, 0, -1):
        a = (xs[j] + xs[j + 1]) / 2
        b = (xs[j - 1] + xs[j]) / 2
        hop(c, a - 0.1, b + 0.1, y=top + 0.08, height=0.35, label=r"\times 10", size="normalsize")
