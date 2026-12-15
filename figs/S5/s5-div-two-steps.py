"""S5, Chapter 10, fig:fdiv-two-steps. 2 divided by 2/3 in two steps: two wholes end to end, each cut into thirds (6
thirds, numbered 1 to 6 in the parts); braces under them mark 3 groups of 2 thirds, numbered 1, 2, 3.

Method: 2 wholes hold 2 x 3 = 6 thirds, and 6 thirds make 6 / 2 = 3 groups of 2 thirds; the program checks
2 / (2/3) = 2 x 3/2 = 3.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import SHADE, kid, strip  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

WHOLES, N, A, L, H = 2, 3, 2, 4.2, 0.8
assert F(WHOLES) / F(A, N) == WHOLES * F(N, A) == 3


@figure("s5-div-two-steps", size=(WIDE, 1.5), alt="Two wholes end to end, each cut into thirds, six thirds in all, numbered 1 to 6. Three braces under them each hold two thirds and are numbered 1, 2 and 3.")
def two_steps(c):
    kid(c)
    xs = []
    for w in range(WHOLES):
        part = strip(c, N, {0, 1} if w == 0 else {1, 2}, at=(w * L, 0), length=L, h=H,
                     labels=[str(w * N + i + 1) for i in range(N)], fill=SHADE)
        xs += part[:-1] if w < WHOLES - 1 else part
    c.segment((L, 0), (L, H + 0.15), color="ink", width=1.8)
    for g in range(WHOLES * N // A):
        c.brace((xs[(g + 1) * A], -0.1), (xs[g * A], -0.1), str(g + 1))
