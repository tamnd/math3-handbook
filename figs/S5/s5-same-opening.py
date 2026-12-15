"""S5, Chapter 5, fig:same-opening. A fence of 7 equal boards. Ben paints 2 boards on Saturday (shaded) and 3 boards
on Sunday (hatched); 2 boards are not painted yet. Braces under the boards name the days.

Method: each board is 1/7 of the fence; the program checks 2/7 + 3/7 = 5/7, which is not 5/14.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, hatch, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N, SAT, SUN = 7, 2, 3
BW, GAP, BH = 0.9, 0.12, 2.4
assert F(SAT, N) + F(SUN, N) == F(SAT + SUN, N) and F(SAT + SUN, N) != F(SAT + SUN, 2 * N)


@figure("s5-same-opening", size=(FULL, 2.3), alt="A fence of seven equal boards. The first two boards are shaded and marked Saturday. The next three boards are hatched and marked Sunday. The last two boards are white.")
def opening(c):
    kid(c)
    total = N * BW + (N - 1) * GAP
    for y in (0.5, BH - 0.6):
        rect(c, -0.2, y, total + 0.2, y + 0.18, fill="white", width=0.6)
    xs = []
    for i in range(N):
        x = i * (BW + GAP)
        xs.append(x)
        f = SHADE if i < SAT else (LIGHT if i < SAT + SUN else "white")
        c.polygon([(x, 0), (x + BW, 0), (x + BW, BH), (x + BW / 2, BH + 0.35), (x, BH)], color="ink", width=0.8,
                  fill=f)
        if SAT <= i < SAT + SUN:
            hatch(c, x, 0, x + BW, BH)
    c.brace((xs[SAT - 1] + BW, -0.12), (xs[0], -0.12), "Saturday", math=False)
    c.brace((xs[SAT + SUN - 1] + BW, -0.12), (xs[SAT], -0.12), "Sunday", math=False)
