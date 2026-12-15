"""S4, Chapter 5, fig:s4-lmul-four-parts. The grid for 46 x 25, not to scale: 46 is cut into 40 and 6, and 25 into
20 and 5. The four parts hold 800, 120, 200 and 30, and their sum is 1150.

Method: area([40, 6], [20, 5]) writes each product; the program checks 800 + 120 + 200 + 30 = 1150 = 46 x 25.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_lmul import area, check  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

COLS, ROWS = [40, 6], [20, 5]
P = [k * r for r in ROWS for k in COLS]
check("parts", P, [800, 120, 200, 30])
check("46 x 25", sum(P), 46 * 25)


@figure("s4-lmul-four-parts", size=(WIDE, 2.3), alt="A grid for 46 times 25. The top side is cut into 40 and 6, the left side into 20 and 5. The four parts hold 800, 120, 200 and 30, and 800 + 120 + 200 + 30 = 1150.")
def four_parts(c):
    kid(c)
    area(c, COLS, ROWS, [2.8, 1.2], [1.4, 0.7])
    c.label((2.0, -2.6), "800 + 120 + 200 + 30 = 1150", pos="center")
