"""S4, Chapter 8, fig:s4-fmul-sum. Why the sum of two multiples of 6 is a multiple of 6: 2 rows of 6 (12) and 3 rows
of 6 (18) put together make 5 rows of 6 (30).

Method: the rows are drawn with the array helper, the second group as rings; the code checks that 12 + 18 = 30 =
5 x 6 and that 30 is in the list of multiples of 6.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_fmul import multiples  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import array, kid  # noqa: E402

M, P, Q = 6, 2, 3
assert P * M + Q * M == (P + Q) * M == 30 and 30 in multiples(M, 60)
STEP = 0.4


@figure("s4-fmul-sum", size=(WIDE, 2.2), alt="An array of 5 rows of 6 counters. The top 2 rows are full counters, with a brace that says 12. The bottom 3 rows are rings, with a brace that says 18. A brace on the right says 5 rows of 6 is 30.")
def summ(c):
    kid(c)
    array(c, P + Q, M, at=(0, 0), step=STEP, r=0.14, ring_rows=Q)
    left = -STEP / 2 - 0.1
    right = (M - 1) * STEP + STEP / 2 + 0.1
    c.brace((left, -(P - 1) * STEP - STEP / 2 + 0.03), (left, STEP / 2), "12")
    c.brace((left, -(P + Q - 1) * STEP - STEP / 2), (left, -(P - 1) * STEP - STEP / 2 - 0.03), "18")
    c.brace((right, STEP / 2), (right, -(P + Q - 1) * STEP - STEP / 2), "5 \\times 6 = 30")
