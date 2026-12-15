"""S6, Chapter 7, fig:rep-cycle. The remainders of 1 / 7 on a circle: 1, 3, 2, 6, 4, 5 and back to 1. On each arrow is
the digit of the quotient that the step writes: 1, 4, 2, 8, 5, 7.

Method: starting from the remainder 1, each step takes 10 r, writes the digit 10 r // 7 and keeps 10 r % 7; the
program runs the steps until the remainder 1 comes back and places the six remainders evenly on a circle.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, kid  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

B = 7
REMS, DIGITS = [1], []
while True:
    r = REMS[-1]
    DIGITS.append(10 * r // B)
    nr = 10 * r % B
    if nr == 1:
        break
    REMS.append(nr)
assert REMS == [1, 3, 2, 6, 4, 5] and DIGITS == [1, 4, 2, 8, 5, 7]
R = 1.5


@figure("s6-rep-cycle", size=(HALF, 2.6), alt="Six circles in a ring with the remainders 1, 3, 2, 6, 4 and 5. Arrows go from each remainder to the next and from 5 back to 1. The arrows carry the digits 1, 4, 2, 8, 5 and 7.")
def cycle(c):
    kid(c)
    n = len(REMS)
    pts = [(R * math.sin(2 * math.pi * i / n), R * math.cos(2 * math.pi * i / n)) for i in range(n)]
    for i in range(n):
        p, q = pts[i], pts[(i + 1) % n]
        dx, dy = q[0] - p[0], q[1] - p[1]
        d = math.hypot(dx, dy)
        a = (p[0] + dx * 0.3 / d, p[1] + dy * 0.3 / d)
        b = (q[0] - dx * 0.3 / d, q[1] - dy * 0.3 / d)
        c.path([a, b], color="accent", width=1.0, arrow="->")
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        k = math.hypot(mx, my)
        c.label((mx * (1 + 0.28 / k), my * (1 + 0.28 / k)), str(DIGITS[i]), pos="center", color="accent",
                size="large")
    for i, p in enumerate(pts):
        c.circle(p, 0.26, color="ink", width=0.8, fill=LIGHT)
        c.label(p, str(REMS[i]), pos="center", size="large")
