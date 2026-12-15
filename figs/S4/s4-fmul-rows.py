"""S4, Chapter 8, fig:s4-fmul-rows. One array, two words: 3 rows of 6 counters make 18. So 18 is a multiple of 6
(and of 3), and 6 and 3 are factors of 18.

Method: the array is drawn from 3 and 6; the code counts the counters and checks that 18 is in the list of multiples
of 6 and that 3 and 6 are in the list of factors of 18.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_fmul import factors, multiples  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import array, kid  # noqa: E402

ROWS, COLS = 3, 6
N = ROWS * COLS
assert N == 18 and N in multiples(COLS, 36) and {ROWS, COLS} <= set(factors(N))
STEP = 0.55


@figure("s4-fmul-rows", size=(WIDE, 1.9), alt="An array of 3 rows with 6 counters in each row, 18 counters in all. A brace on the left says 3 rows, and a brace on top says 6 in a row.")
def rows(c):
    kid(c)
    array(c, ROWS, COLS, at=(0, 0), step=STEP, r=0.19)
    top = STEP / 2 + 0.12
    left = -STEP / 2 - 0.12
    c.brace((left - 0.05, -(ROWS - 1) * STEP - STEP / 2), (left - 0.05, top - 0.12), "3 \\text{ rows}")
    c.brace((-STEP / 2, top), ((COLS - 1) * STEP + STEP / 2, top), "6 \\text{ in a row}")
    c.label(((COLS - 1) * STEP + 0.55, -STEP), "= 18", pos="right", size="Large", gap=0)
