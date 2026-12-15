"""F1, Chapter 8, fig:divisor-lattice-60. The twelve divisors of 60, ordered by divisibility.

60 = 2^2 * 3 * 5, so its divisors are the numbers 2^i 3^j 5^k with 0 <= i <= 2, 0 <= j <= 1, 0 <= k <= 1. A line
joins d to p d when p is a prime and p d divides 60; going up a line multiplies by a prime. The divisors 12 and 20 are
marked: the highest divisor below both is gcd(12, 20) = 4, and the lowest divisor above both is lcm(12, 20) = 60.
The method: the program builds the divisors from the exponents, checks them against the divisors of 60 found by trial,
checks that each line is a multiplication by a prime, and checks the gcd and the lcm with math.gcd and math.lcm.
"""

import math

from mhb.figlib import figure

DIV = {}
for i in range(3):
    for j in range(2):
        for k in range(2):
            DIV[(i, j, k)] = 2 ** i * 3 ** j * 5 ** k
assert sorted(DIV.values()) == [d for d in range(1, 61) if 60 % d == 0]
EDGES = []
for (i, j, k), d in DIV.items():
    for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        t = (i + e[0], j + e[1], k + e[2])
        if t in DIV:
            assert DIV[t] // d in (2, 3, 5) and DIV[t] % d == 0
            EDGES.append(((i, j, k), t))
assert len(EDGES) == 2 * 2 * 2 + 3 * 1 * 2 + 3 * 2 * 1 == 20
assert math.gcd(12, 20) == 4 and math.lcm(12, 20) == 60


def pos(t):
    i, j, k = t
    return (-1.25 * i - 0.25 * j + 0.75 * k, 0.5 * i + 1.0 * j + 1.5 * k)


ALT = ("A diagram of the twelve divisors of 60: 1 at the bottom, 60 at the top, joined by twenty lines, each a "
       "multiplication by 2, 3 or 5. The divisors 12 and 20 are marked, and so are 4, the highest divisor under both, "
       "and 60, the lowest divisor over both.")

MARK = {12, 20}
GL = {4, 60}


@figure("f1-divisor-lattice-60", size=(2.6, 2.6), alt=ALT)
def lattice(c):
    for s, t in EDGES:
        c.path([pos(s), pos(t)], color="muted", width=0.6)
    for t, d in DIV.items():
        col = "accent" if d in MARK else "ink"
        c.point(pos(t), color=col, r=2.6 if d in MARK | GL else 1.8, hollow=d in GL)
        c.label(pos(t), str(d), pos="right", size="footnotesize", gap=4, color=col)
