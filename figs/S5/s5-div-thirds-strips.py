"""S5, Chapter 10, fig:fdiv-thirds-strips. How many thirds are in 2: two strips of one whole each, end to end, each cut
into 3 equal parts; the 6 parts are numbered 1 to 6, and a thick line marks the join of the two wholes.

Method: 2 wholes of 3 thirds each give 2 x 3 = 6 thirds; the program checks 2 / (1/3) = 6.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, strip  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

WHOLES, N, L, H = 2, 3, 4.5, 0.8
assert F(WHOLES) / F(1, N) == WHOLES * N == 6


@figure("s5-div-thirds-strips", size=(WIDE, 1.2), alt="Two strips of one whole each, end to end, each cut into three equal parts. The six parts are numbered 1 to 6, and a thick line marks where the first whole ends.")
def thirds_strips(c):
    kid(c)
    for w in range(WHOLES):
        strip(c, N, N, at=(w * L, 0), length=L, h=H, labels=[str(w * N + i + 1) for i in range(N)])
    c.segment((L, 0), (L, H + 0.15), color="ink", width=1.8)
