"""S6, Chapter 6, fig:ddiv-scale-chain. The division 4.2 / 0.06 made easy in two steps: multiply both numbers by 10 to
get 42 / 0.6, and again to get 420 / 6 = 70. Each arrow says "both times 10".

Method: the three divisions are computed from (4.2, 0.06) with Fractions; the program checks that all three have the
quotient 70.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, dec, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A, B = F(42, 10), F(6, 100)
PAIRS = [(A * 10 ** k, B * 10 ** k) for k in range(3)]
assert all(a / b == 70 for a, b in PAIRS) and PAIRS[2][1].denominator == 1
W, H, GAP = 2.2, 0.8, 1.3


@figure("s6-ddiv-scale-chain", size=(FULL, 1.2), alt="Three boxes in a row: 4.2 divided by 0.06, then 42 divided by 0.6, then 420 divided by 6 equals 70. The arrows between them say both times 10.")
def scale_chain(c):
    kid(c)
    for i, (a, b) in enumerate(PAIRS):
        x = i * (W + GAP)
        rect(c, x, 0, x + W, H, fill=LIGHT)
        tail = r" = 70" if i == 2 else ""
        c.label((x + W / 2, H / 2), f"{dec(a)} \\div {dec(b)}{tail}", pos="center", size="large")
        if i < 2:
            c.path([(x + W + 0.1, H / 2), (x + W + GAP - 0.1, H / 2)], color="accent", width=1.0, arrow="->")
            c.text((x + W + GAP / 2, H / 2 + 0.15), "both", pos="above", size="small", color="accent")
            c.label((x + W + GAP / 2, H / 2 - 0.15), r"\times 10", pos="below", size="small", color="accent")
