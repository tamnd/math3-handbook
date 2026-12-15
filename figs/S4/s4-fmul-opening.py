"""S4, Chapter 8, fig:s4-fmul-opening. Kim sets out 24 chairs in equal rows in front of a stage: 4 rows of 6 chairs.

Method: the chairs are drawn from the numbers of rows and chairs in a row; the code checks that 4 x 6 = 24 and that
(4, 6) is one of the factor pairs of 24.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_fmul import FILL, LIGHT, pairs, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

ROWS, COLS, N = 4, 6, 24
assert ROWS * COLS == N and (ROWS, COLS) in pairs(N)
STEP, S = 0.62, 0.36


def chair(c, x, y):
    """A chair seen from above: a seat centred at (x, y), and its back on the side away from the stage."""
    rect(c, x - S / 2, y - S / 2, x + S / 2, y + S / 2, fill=LIGHT)
    rect(c, x - S / 2, y - S / 2 - 0.09, x + S / 2, y - S / 2, fill=FILL)


@figure("s4-fmul-opening", size=(FULL, 2.6), alt="A stage at the top. In front of it, 24 chairs in 4 rows, with 6 chairs in each row. The backs of the chairs face away from the stage.")
def opening(c):
    kid(c)
    w = (COLS - 1) * STEP
    rect(c, -0.4, 0.55, w + 0.4, 1.05, fill=LIGHT)
    c.label((w / 2, 0.8), "stage", pos="center", math=False, size="normalsize")
    n = 0
    for i in range(ROWS):
        for j in range(COLS):
            chair(c, j * STEP, -i * STEP - 0.1)
            n += 1
    assert n == N
    c.brace((w + 0.35, -0.1 + S / 2), (w + 0.35, -(ROWS - 1) * STEP - 0.19 - S / 2), "4 \\text{ rows}")
    c.brace((w + S / 2, -(ROWS - 1) * STEP - 0.45), (-S / 2, -(ROWS - 1) * STEP - 0.45), "6 \\text{ in a row}")
