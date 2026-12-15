"""S6, Chapter 2, fig:dpl-zeros. Two hundred squares: (a) 0.5 with 50 cells shaded (5 columns), (b) 0.05 with 5
cells shaded (half of one column). The zero after the point in 0.05 keeps the 5 in the hundredths.

Method: the shaded cells are 100 times the number, computed as a Fraction and checked to be whole.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, hundred_square, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

NUMS = [F(5, 10), F(5, 100)]
CELLS = [v * 100 for v in NUMS]
assert all(n.denominator == 1 for n in CELLS) and CELLS == [50, 5]


@figure("s6-dpl-zeros", size=(WIDE, 1.9), alt="Two hundred squares. In the first, 50 cells are shaded for 0.5. In the second, 5 cells are shaded for 0.05.")
def zeros(c):
    kid(c)
    for i, (v, n) in enumerate(zip(NUMS, CELLS)):
        x = i * 4.2
        hundred_square(c, int(n), at=(x, 0), w=2.6)
        c.label((x + 1.3, 2.7), dec(v), pos="above")
        c.text((x + 1.3, -0.1), f"({'ab'[i]})", pos="below", size="normalsize")
