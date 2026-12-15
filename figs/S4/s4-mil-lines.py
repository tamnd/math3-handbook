"""S4, Chapter 1, fig:s4-mil-lines. Number lines for big numbers, each with its own step: (a) 0 to 10 000 in
thousands, with dots at 4000 and 7500; (b) 3000 to 4000 in hundreds, with a dot at 3600; (c) 0 to 1 000 000 in
hundred thousands, with a dot at 500 000, half a million.

Method: each line maps a number v to x = (v - start) / step times the gap between ticks. The code checks that each
dot lies between the ends of its line and that 7500 and 500 000 are halfway between their neighbours.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import dot, line, tex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

LEN = 10.0
LINES = [(0, 10_000, 1000, 500, [4000, 7500]), (3000, 4000, 100, None, [3600]),
         (0, 1_000_000, 100_000, None, [500_000])]
for a, b, step, small, pts in LINES:
    assert (b - a) // step == 10 and all(a <= p <= b for p in pts)
assert 7500 == (7000 + 8000) // 2 and 500_000 == 1_000_000 // 2


@figure("s4-mil-lines", size=(FULL, 2.6), alt="Three number lines. The first goes from 0 to 10 000 in steps of 1000, with dots at 4000 and 7500. The second goes from 3000 to 4000 in steps of 100, with a dot at 3600. The third goes from 0 to 1 000 000 in steps of 100 000, with a dot at 500 000.")
def lines(c):
    kid(c)
    for i, (a, b, step, small, pts) in enumerate(LINES):
        y = -2.0 * i
        X = line(c, a, b, step, LEN / (b - a), y=y, small=small, size="small")
        for p in pts:
            dot(c, X(p), y, f"${tex(p)}$", size="normalsize")
