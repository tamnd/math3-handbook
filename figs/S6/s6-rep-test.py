"""S6, Chapter 7, fig:rep-test. The test on the denominator for 40 and for 12, as two ladders of divisions. For 40:
divide by 2 three times (20, 10, 5), then by 5 once, and reach 1, so 1/40 ends. For 12: divide by 2 twice (6, 3),
then stop at 3, so 1/12 does not end.

Method: the program runs the test: it divides by 2 while it can and then by 5 while it can, and writes each step;
the last number decides the box at the foot of the ladder.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, kid, rect  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402


def ladder(d):
    steps = []
    for p in (2, 5):
        while d % p == 0:
            steps.append((p, d // p))
            d //= p
    return steps, d


CASES = [40, 12]
assert ladder(40) == ([(2, 20), (2, 10), (2, 5), (5, 1)], 1)
assert ladder(12) == ([(2, 6), (2, 3)], 3)
RH = 0.5


@figure("s6-rep-test", size=(HALF, 2.6), alt="Two ladders. Left: 40, then divided by 2 is 20, by 2 is 10, by 2 is 5, by 5 is 1, so the decimal ends. Right: 12, then divided by 2 is 6, by 2 is 3, and 3 cannot be divided by 2 or 5, so the decimal does not end.")
def test(c):
    kid(c)
    for i, d in enumerate(CASES):
        x = i * 2.9
        steps, last = ladder(d)
        c.label((x + 1.0, 0), str(d), pos="center", size="large")
        for k, (p, q) in enumerate(steps):
            y = -(k + 1) * RH
            c.label((x + 0.15, y + RH / 2), f"\\div {p}", pos="center", size="normalsize", color="accent")
            c.path([(x + 0.55, y + RH - 0.12), (x + 0.55, y + 0.12)], color="accent", width=0.7, arrow="->")
            c.label((x + 1.0, y), str(q), pos="center", size="large")
        y = -(len(steps) + 1) * RH - 0.25
        word = "ends" if last == 1 else "does not end"
        rect(c, x + 0.1, y - 0.25, x + 1.9, y + 0.25, fill=LIGHT if last == 1 else "white")
        c.text((x + 1.0, y), word, pos="center", size="normalsize")
