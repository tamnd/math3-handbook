"""S4, Chapter 8, fig:s4-fmul-tens. Why the last digit tells. (a) A ten is 5 pairs, so it is a multiple of 2. (b) A
ten is 2 fives, so it is a multiple of 5. (c) 47 is 4 tens and 7 ones: the tens make pairs, and of the 7 ones, 3 pairs
and 1 left over. So 47 is not a multiple of 2, and the leftover comes from the last digit.

Method: the rods are cut from 10 = 5 x 2 = 2 x 5; for 47 the code checks that 40 % 2 == 0, so 47 % 2 == 7 % 2 == 1,
and draws the 7 ones as 3 pairs and 1 left over.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_fmul import FILL, LIGHT, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

U = 0.26
assert 10 == 5 * 2 == 2 * 5
N = 47
T, O = divmod(N, 10)
assert (T * 10) % 2 == 0 and N % 2 == O % 2 == 1


def rod(c, x, y, group, fills=(LIGHT, FILL)):
    """A rod of 10 unit squares standing up from (x, y), tinted in groups of `group` in turn."""
    for i in range(10):
        rect(c, x, y + i * U, x + U, y + (i + 1) * U, fill=fills[(i // group) % 2], width=0.5)
    rect(c, x, y, x + U, y + 10 * U, fill=None)


@figure("s4-fmul-tens", size=(FULL, 3.2), panels=3, ratios=(0.8, 0.8, 1.6), alt="First, a rod of 10 squares coloured in 5 pairs. Second, a rod of 10 squares coloured in 2 groups of 5. Third, 4 rods of ten in pairs and 7 single squares: 3 pairs and 1 square left over.")
def tens(a, b, c):
    for p in (a, b, c):
        kid(p)
    rod(a, 0, 0, 2)
    a.label((U / 2, -0.1), "10 = 5 \\times 2", pos="below", size="normalsize")
    a.caption = "5 pairs"
    rod(b, 0, 0, 5)
    b.label((U / 2, -0.1), "10 = 2 \\times 5", pos="below", size="normalsize")
    b.caption = "2 fives"
    for k in range(T):
        rod(c, k * (U + 0.08), 0, 2)
    x = T * (U + 0.08) + 0.3
    for i in range(O):
        pair, left = divmod(i, 2)
        fill = LIGHT if i < O - O % 2 else "white"
        rect(c, x + left * U, pair * (U + 0.12), x + (left + 1) * U, pair * (U + 0.12) + U, fill=fill, width=0.8)
    c.label((x + U, 4 * (U + 0.12) - 0.05), "1 \\text{ left}", pos="above", size="normalsize")
    c.label(((x + 2 * U) / 2, -0.1), "47 = 40 + 7", pos="below", size="normalsize")
    c.caption = "47"
