"""N16, Chapter 2, fig:prc-kac. The columns over A = [0, 0.1) for the rotation by the golden angle.

A column stands over the points of A with the same return time r and has r floors of height 1. The program finds the
return times from the angle, checks that they are 5, 13 and 8 from left to right, that the widths add up to 0.1, and
that the area of all floors is 1, as the theorem of Kac says.
"""

import math

from mhb.figlib import FULL, figure, tint

ALT = ("Three columns of unit boxes over the interval from 0 to 0.1. A narrow column of 5 floors, a wide column of 13 "
       "floors and a wide column of 8 floors. Arrows go up from floor to floor.")
GOLD = (math.sqrt(5) - 1) / 2
A = 0.1


def back(x):
    n, y = 1, (x + GOLD) % 1
    while y >= A:
        n, y = n + 1, (y + GOLD) % 1
    return n


CUTS = [0, A - (5 * GOLD - 3), 5 - 8 * GOLD, A]
TIMES = [5, 13, 8]
for a, b, r in zip(CUTS, CUTS[1:], TIMES):
    assert all(back(a + (b - a) * s) == r for s in (1e-9, 0.25, 0.5, 0.75, 1 - 1e-9))
AREA = sum(r * (b - a) for a, b, r in zip(CUTS, CUTS[1:], TIMES))
assert abs(AREA - 1) < 1e-12


@figure("n16-prc-kac", size=(FULL * 0.8, 3.1), aspect="auto", alt=ALT)
def kac(c):
    for a, b, r in zip(CUTS, CUTS[1:], TIMES):
        for k in range(r):
            c.polygon([(a, k), (b, k), (b, k + 1), (a, k + 1)], fill=tint("accent", 0.65 if k == 0 else 0.88),
                      color="accent", width=0.5)
        m = (a + b) / 2
        for k in range(r - 1):
            c.arrow((m, k + 0.55), (m, k + 1.45), color="ink", width=0.5)
        c.label((m, r), rf"r_A = {r}", pos="above", size="footnotesize", gap=3)
    c.segment((0, 0), (A, 0), color="ink", width=1.0)
    for x, s in zip(CUTS, ("0", "0.0098", "0.0557", "0.1")):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), s, pos="below", size="footnotesize", gap=3)
    c.label((A, 0.5), "A", pos="right", gap=4)
    c.label((A, 1.5), "TA", pos="right", gap=4)
    c.label((A, 2.5), "T^2A", pos="right", gap=4)
