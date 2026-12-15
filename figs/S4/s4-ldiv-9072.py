"""S4, Chapter 6, fig:s4-ldiv-9072. 9072 / 36. (a) The multiples of 36 from 1 x 36 to 9 x 36; the ones that the
division uses, 72 and 180, are in the accent. (b) The long division: 90 hundreds give 2 (72), 187 tens give 5 (180),
and 72 ones give 2 (72), so 9072 / 36 = 252.

Method: the table is [k * 36 for k in 1..9]; long_steps(9072, 36) gives the quotient digits and the rows, which the
program checks against the table.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ldiv import check, long_division, long_steps  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

TABLE = [k * 36 for k in range(1, 10)]
_, Q, ROWS, R = long_steps(9072, 36)
check("quotient", (Q, R), ([None, 2, 5, 2], 0))
USED = [int(t) for t, _, u in ROWS if u]
check("used", USED, [72, 180, 72])
assert all(u in TABLE for u in USED)


@figure("s4-ldiv-9072", size=(WIDE, 3.3), panels=2, ratios=(0.8, 1), share=False, alt="Left: the multiples of 36, from 1 times 36 is 36 to 9 times 36 is 324; 72 and 180 are marked. Right: the long division of 9072 by 36 with the quotient 252.")
def d9072(a, b):
    kid(a)
    kid(b)
    for k, v in enumerate(TABLE, start=1):
        col = "accent" if v in USED else "ink"
        a.label((0, -0.36 * k), f"{k} \\times 36 = {v}", pos="right", size="normalsize", color=col)
    a.caption = "the table of 36"
    long_division(b, 9072, 36)
    b.caption = "$9072 \\div 36$"
