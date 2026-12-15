"""S6, Chapter 3, fig:rnd-squares-compare. Two hundred squares. (a) 0.3: three full columns, 30 cells. (b) 0.25: two
full columns and 5 cells of the third, 25 cells. The shaded part of (a) is larger, so 0.3 > 0.25.

Method: the shaded cells are 100 times each number, computed with Fractions; the program checks that 0.3 has more
cells than 0.25.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, hundred_square, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

NUMS = [F(3, 10), F(25, 100)]
CELLS = [int(v * 100) for v in NUMS]
assert [v * 100 for v in NUMS] == CELLS and CELLS[0] > CELLS[1]
W = 2.8


@figure("s6-rnd-squares-compare", size=(WIDE, 2.0), alt="Two hundred squares. The first shows 0.3 with 3 full columns shaded. The second shows 0.25 with 2 full columns and 5 more cells shaded. The first has more shaded.")
def squares_compare(c):
    kid(c)
    for i, (v, n) in enumerate(zip(NUMS, CELLS)):
        x = i * 4.6
        hundred_square(c, n, at=(x, 0), w=W)
        c.label((x + W / 2, W + 0.05), dec(v), pos="above")
        c.text((x + W / 2, -0.1), f"({'ab'[i]})", pos="below", size="normalsize")
