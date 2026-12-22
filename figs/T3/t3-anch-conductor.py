"""T3, Chapter 4, fig:anch-conductor. The divisors of 24 with the number of primitive characters modulo each one.

The program counts phi(d) and solves sum_{d | n} phi*(d) = phi(n), then checks eq:anch-primitive-count."""

import math

from _ands import divisors
from mhb.figlib import WIDE, figure

STAR = {}
for n in divisors(24):
    phi = sum(math.gcd(a, n) == 1 for a in range(1, n + 1))
    STAR[n] = phi - sum(STAR[d] for d in divisors(n) if d < n)
assert STAR == {1: 1, 2: 0, 3: 1, 4: 1, 6: 0, 8: 2, 12: 1, 24: 2} and sum(STAR.values()) == 8
ALT = ("Eight boxes in two rows. The lower row has the divisors 1, 2, 4, 8 and the upper row 3, 6, 12, 24. Lines join "
       "neighbours. The numbers below the divisors are 1, 0, 1, 2 in the lower row and 1, 0, 1, 2 in the upper row.")


@figure("t3-anch-conductor", size=(WIDE, 1.8), alt=ALT)
def conductor(c):
    at = {2 ** i * 3 ** j: (2.0 * i, 1.7 * j) for i in range(4) for j in range(2)}
    for d in at:
        for p in (2, 3):
            if d * p in at:
                c.segment(at[d], at[d * p], color="muted", width=0.7)
    for d, (x, y) in at.items():
        c.rounded_rect(x - 0.42, y - 0.5, x + 0.42, y + 0.5, 0.12, fill="white", color="ink", width=0.7)
        c.label((x, y + 0.22), str(d), pos="center", size="small", gap=0)
        c.construction((x - 0.3, y), (x + 0.3, y))
        c.label((x, y - 0.25), str(STAR[d]), pos="center", size="small", color="accent", gap=0)
