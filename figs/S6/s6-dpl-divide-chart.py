"""S6, Chapter 2, fig:dpl-divide-chart. Dividing by 10 again and again in a place value chart: the rows are 45, 4.5,
0.45 and 0.045. An arrow joins each digit to the same digit in the next row, one place to the right. Zeros fill the
empty places between the point and the digits.

Method: each row is the row above divided by 10, checked with Fractions; shift_chart() computes the shift and checks
each digit.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid  # noqa: E402
from _s6_dpl import shift_chart  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

ROWS = [F(45, 10 ** k) for k in range(4)]
assert ROWS[-1] == F(45, 1000)


@figure("s6-dpl-divide-chart", size=(WIDE, 3.0), alt="A place value chart from hundreds to thousandths with the rows 45, 4.5, 0.45 and 0.045. Arrows join each digit to the same digit one place to the right in the next row, with the label divided by 10.")
def divide_chart(c):
    kid(c)
    shift_chart(c, ROWS, left=3, right=3, cw=1.7, ch=0.9, labels=[r"\div 10"] * 3)
