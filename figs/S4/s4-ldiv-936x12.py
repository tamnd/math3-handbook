"""S4, Chapter 6, fig:s4-ldiv-936x12. 936 / 12. (a) The multiples of 12 from 1 x 12 to 9 x 12; the two that the
division uses, 84 and 96, are in the accent. (b) The long division: 93 tens give 7 tens (84), and the 96 ones that
are left give 8 (96), so 936 / 12 = 78.

Method: the table is [k * 12 for k in 1..9]; long_steps(936, 12) gives the quotient digits [None, 7, 8] and the rows
84 and 96, which the program checks against the table.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ldiv import check, long_division, long_steps  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

TABLE = [k * 12 for k in range(1, 10)]
_, Q, ROWS, R = long_steps(936, 12)
check("quotient", (Q, R), ([None, 7, 8], 0))
USED = [int(t) for t, _, u in ROWS if u]
check("used", USED, [84, 96])
assert all(u in TABLE for u in USED)


@figure("s4-ldiv-936x12", size=(WIDE, 2.9), panels=2, ratios=(0.8, 1), share=False, alt="Left: the multiples of 12, from 1 times 12 is 12 to 9 times 12 is 108; 84 and 96 are marked. Right: the long division of 936 by 12 with the quotient 78.")
def d936(a, b):
    kid(a)
    kid(b)
    for k, v in enumerate(TABLE, start=1):
        col = "accent" if v in USED else "ink"
        a.label((0, -0.33 * k), f"{k} \\times 12 = {v}", pos="right", size="normalsize", color=col)
    a.caption = "the table of 12"
    long_division(b, 936, 12)
    b.caption = "$936 \\div 12$"
