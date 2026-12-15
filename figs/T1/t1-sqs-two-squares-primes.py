"""T1, Chapter 6, fig:sqs-two-squares-primes. The primes below 200 that are sums of two squares.

Each prime p < 200 with p = 2 or p = 1 (mod 4) is drawn at the lattice point (x, y) with x >= y >= 1 and
x^2 + y^2 = p; there are 22 of them (2 and the 21 primes 1 mod 4), each with one point. The 24 primes 3 (mod 4)
below 200 have no point. The program checks the counts and the uniqueness of each point.
"""

import math

from mhb.figlib import WIDE, figure


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


PR = [p for p in range(2, 200) if is_prime(p)]
PTS = {}
for p in PR:
    r = [(x, y) for x in range(1, 15) for y in range(1, x + 1) if x * x + y * y == p]
    assert len(r) == (1 if p == 2 or p % 4 == 1 else 0)
    if r:
        PTS[p] = r[0]
assert len(PTS) == 22 and sum(1 for p in PR if p % 4 == 3) == 24

ALT = ("Lattice points (x, y) with x at least y at least 1, each labelled with the prime x squared plus y squared "
       "when that number is a prime below 200: (1, 1) is 2, (2, 1) is 5, (3, 2) is 13, (4, 1) is 17, up to "
       "(14, 1) is 197 and (10, 9) is 181. A dashed quarter circle of radius the square root of 200 bounds them. "
       "The 22 marked primes are 2 and the primes 1 modulo 4.")


@figure("t1-sqs-two-squares-primes", size=(WIDE, 2.9), alt=ALT)
def primes(c):
    c.axes(0, 15, 0, 10.4, xlabel="x", ylabel="y", xticks=[1, 5, 10, 14], yticks=[1, 5, 9], over=0.4)
    c.arc((0, 0), math.sqrt(200), 0, 45, color="muted", width=0.5, dash="dashed")
    c.segment((0, 0), (10, 10), color="light", width=0.5)
    for p, (x, y) in PTS.items():
        c.point((x, y), color="series2" if p == 2 else "series1", r=1.4)
        c.label((x, y), str(p), pos="below", size="tiny", math=False, gap=1.2)
