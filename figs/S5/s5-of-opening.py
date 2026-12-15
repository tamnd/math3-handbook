"""S5, Chapter 8, fig:of-opening. Kim's 12 cherries in 3 equal rows of 4, each row in a dashed box. The cherries of
the first two rows are full: they are the 2/3 of the cherries that Kim gives to Ben.

Method: 12 is cut into 3 equal groups of 12 / 3 = 4; two groups hold 2 x 4 = 8 cherries; the program checks this.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import counters, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TOTAL, PARTS, TAKE = 12, 3, 2
EACH = TOTAL // PARTS
assert EACH * PARTS == TOTAL and TAKE * EACH == 8
STEP = 0.8


@figure("s5-of-opening", size=(WIDE, 2.2), alt="Twelve cherries in three dashed boxes of four. The cherries in the first two boxes are full; those in the last box are empty rings.")
def opening(c):
    kid(c)
    for g in range(PARTS):
        y = -g * 0.95
        counters(c, EACH, EACH if g < TAKE else 0, at=(0, y), cols=EACH, step=STEP, r=0.3)
        rect(c, -0.42, y - 0.42, (EACH - 1) * STEP + 0.42, y + 0.42, fill=None, width=0.6, dash="dashed")
