"""S4, Chapter 6, fig:s4-ldiv-zeros. Two long divisions with a 0 in the quotient, in the accent. (a) 816 / 8 = 102:
the 1 ten is too few for 8, so the tens digit of the quotient is 0. (b) 1236 / 4 = 309: the 3 tens are too few for 4.

Method: long_steps() gives the quotient digits; the program checks [1, 0, 2] and [None, 3, 0, 9].
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ldiv import check, long_division, long_steps  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

_, Q1, _, R1 = long_steps(816, 8)
_, Q2, _, R2 = long_steps(1236, 4)
check("816", (Q1, R1), ([1, 0, 2], 0))
check("1236", (Q2, R2), ([None, 3, 0, 9], 0))


@figure("s4-ldiv-zeros", size=(WIDE, 2.2), alt="Left: the long division of 816 by 8 with the quotient 102; the 0 is marked. Right: the long division of 1236 by 4 with the quotient 309; the 0 is marked.")
def zeros(c):
    kid(c)
    one = long_division(c, 816, 8, at=(0.0, 0.0))
    two = long_division(c, 1236, 4, at=(2.9, 0.0))
    y = min(one["y"], two["y"]) - 0.35
    c.label(((one["x"][0] + one["x"][-1]) / 2, y), r"\text{(a) } 816 \div 8", pos="center", size="normalsize")
    c.label(((two["x"][0] + two["x"][-1]) / 2, y), r"\text{(b) } 1236 \div 4", pos="center", size="normalsize")
