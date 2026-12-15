"""S6, Chapter 2, fig:dpl-times-chart. Multiplying by 10 again and again in a place value chart: the rows are 0.347,
3.47, 34.7 and 347. An arrow joins each digit to the same digit in the next row, one place to the left. The point
stays where it is; the digits move.

Method: each row is 10 times the row above, checked with Fractions; shift_chart() computes the shift from the ratio
of the rows and checks that each digit lands on the same digit.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid  # noqa: E402
from _s6_dpl import shift_chart  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

ROWS = [F(347, 1000) * 10 ** k for k in range(4)]
assert ROWS[-1] == 347


@figure("s6-dpl-times-chart", size=(WIDE, 3.0), alt="A place value chart from hundreds to thousandths with the rows 0.347, 3.47, 34.7 and 347. Arrows join each digit to the same digit one place to the left in the next row, with the label times 10.")
def times_chart(c):
    kid(c)
    shift_chart(c, ROWS, left=3, right=3, cw=1.7, ch=0.9, labels=[r"\times 10"] * 3)
