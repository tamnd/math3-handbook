"""S6, Chapter 4, fig:dadd-place-chart. 2.35 + 1.4 in a place value chart with the columns ones, tenths and
hundredths: the rows 2 3 5, 1 4 (empty), and the sum 3 7 5, each with the point after the ones.

Method: place_chart() with the digits of dec() of each number; the program checks 2.35 + 1.4 = 3.75 and that each
column of the sum is the sum of its column.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid, place_chart  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B = F("2.35"), F("1.4")
S = dec(A + B)
assert S == "3.75"
ROWS = [["2", "3", "5"], ["1", "4", ""], [S[0], S[2], S[3]]]
assert all(int(ROWS[0][j]) + int(ROWS[1][j] or 0) == int(ROWS[2][j]) for j in range(3))


@figure("s6-dadd-place-chart", size=(WIDE * 0.7, 2.0), alt="A place value chart with the columns ones, tenths and hundredths. The rows are 2.35, 1.4 and the sum 3.75.")
def place(c):
    kid(c)
    xs = place_chart(c, ["ones", "tenths", "hundredths"], ROWS, cw=1.75, ch=0.65, point_after=0, head_size="small")
    c.label((xs[0] - 0.3, 0.65 * 1.5), "+", pos="center")
    c.segment((xs[0], 0.65), (xs[-1], 0.65), color="ink", width=1.6)
