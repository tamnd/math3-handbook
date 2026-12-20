"""S6, Chapter 8, fig:metric-move. A place value chart with the columns hundreds, tens, ones, tenths and hundredths.
The first row is 2.45 (metres); the second row is 245 (centimetres). Arrows show that each digit moves two places to
the left when we multiply by 100.

Method: the digits of each row come from dec() of 245/100 and of 245; an assert checks that the second number is 100
times the first. The arrows join the centres of the cells of the same digit.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid, place_chart  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

M = F(245, 100)
CM = M * 100
assert dec(M) == "2.45" and dec(CM) == "245"
ROW1 = ["", "", "2", "4", "5"]
ROW2 = ["2", "4", "5", "", ""]
CW, CH = 1.5, 0.75


@figure("s6-metric-move", size=(WIDE, 2.0), alt="A place value chart. The row 2.45 metres becomes 245 centimetres: each digit moves two places to the left.")
def move(c):
    kid(c)
    xs = place_chart(c, ["hundreds", "tens", "ones", "tenths", "hundredths"], [ROW1, ROW2], cw=CW, ch=CH,
                     point_after=2, head_size="footnotesize")
    top = 3 * CH

    def yc(r):
        return top - (r + 2) * CH + CH / 2

    for j in range(2, 5):
        c.path([((xs[j] + xs[j + 1]) / 2 - 0.15, yc(0) - 0.22), ((xs[j - 2] + xs[j - 1]) / 2 + 0.2, yc(1) + 0.22)],
               color="accent", width=0.9, arrow="->")
    c.label((xs[0] - 0.2, yc(0)), r"2.45\ \text{m}", pos="left", size="normalsize")
    c.label((xs[0] - 0.2, yc(1)), r"245\ \text{cm}", pos="left", size="normalsize")
    c.label((xs[-1] + 0.2, (yc(0) + yc(1)) / 2), r"\times 100", pos="right", color="accent")
