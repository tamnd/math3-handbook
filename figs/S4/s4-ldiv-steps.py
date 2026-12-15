"""S4, Chapter 6, fig:s4-ldiv-steps. Two long divisions by a one-digit number. (a) 168 / 7 = 24: there is no
quotient digit over the 1, because 1 hundred is too few for 7. (b) 757 / 4 = 189 r 1: the rows are 4, 35, 32, 37, 36
and the remainder 1.

Method: long_steps() gives the quotients and rows; the program checks 24, 189 and the remainder 1, and that
4 x 189 + 1 = 757.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ldiv import check, long_division, long_steps  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

_, Q1, _, R1 = long_steps(168, 7)
_, Q2, ROWS2, R2 = long_steps(757, 4)
check("168", (Q1, R1), ([None, 2, 4], 0))
check("757", (Q2, R2), ([1, 8, 9], 1))
check("rows", [t for t, _, _ in ROWS2], ["4", "35", "32", "37", "36", "1"])
assert 4 * 189 + 1 == 757


@figure("s4-ldiv-steps", size=(WIDE, 2.6), alt="Left: the long division of 168 by 7, with the quotient 24 over the 6 and the 8. Right: the long division of 757 by 4, with the quotient 189 and the remainder 1.")
def steps(c):
    kid(c)
    one = long_division(c, 168, 7, at=(0.0, 0.0))
    two = long_division(c, 757, 4, at=(2.9, 0.0))
    y = min(one["y"], two["y"]) - 0.35
    c.label(((one["x"][0] + one["x"][-1]) / 2, y), r"\text{(a) } 168 \div 7", pos="center", size="normalsize")
    c.label(((two["x"][0] + two["x"][-1]) / 2, y), r"\text{(b) } 757 \div 4", pos="center", size="normalsize")
