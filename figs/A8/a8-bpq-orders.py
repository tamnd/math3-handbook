"""A8, Chapter 7, fig:bpq-orders. The numbers 1 to 1000 with at most two distinct prime factors.

The program factors each n from 1 to 1000 by trial division. It checks that 702 numbers (with 1) have at most two
distinct prime factors and 298 have three or more, and that each of the orders 60, 168, 360, 504 and 660 of the
simple groups A_5, GL_3(F_2), A_6, PSL_2(F_8) and PSL_2(F_11) has three or more.
"""

from mhb.figlib import FULL, figure


def primes_of(n):
    out, p = set(), 2
    while p * p <= n:
        while n % p == 0:
            out.add(p)
            n //= p
        p += 1
    if n > 1:
        out.add(n)
    return out


TWO = {n for n in range(1, 1001) if len(primes_of(n)) <= 2}
assert len(TWO) == 702 and 1000 - len(TWO) == 298
SIMPLE = (60, 168, 360, 504, 660)
assert all(len(primes_of(n)) >= 3 for n in SIMPLE)

ALT = ("A grid of 25 rows of 40 cells for the numbers 1 to 1000, row by row from the top. The 702 cells of numbers "
       "with at most two distinct prime factors are shaded; the 298 cells with three or more are white. The white "
       "cells of 60, 168, 360, 504 and 660 have a thick outline and a label.")


@figure("a8-bpq-orders", size=(FULL, 3.4), alt=ALT)
def orders(c):
    s = 0.32
    for n in sorted(TWO):
        r, k = divmod(n - 1, 40)
        x, y = k * s, -r * s
        c.region([(x, y), (x + s, y), (x + s, y - s), (x, y - s)], color="series1", k=0.35)
    for r in range(26):
        c.segment((0, -r * s), (40 * s, -r * s), color="light", width=0.3)
    for k in range(41):
        c.segment((k * s, 0), (k * s, -25 * s), color="light", width=0.3)
    for r in range(0, 25, 4):
        c.label((-0.08, -r * s - s / 2), str(40 * r + 1), pos="left", size="tiny", color="muted")
    for n in SIMPLE:
        r, k = divmod(n - 1, 40)
        x, y = k * s, -r * s
        c.polygon([(x, y), (x + s, y), (x + s, y - s), (x, y - s)], color="ink", width=1.3)
        side = "left" if k > 30 else "right"
        c.label((x if side == "left" else x + s, y - s / 2), str(n), pos=side, size="scriptsize", halo=True, gap=2)
