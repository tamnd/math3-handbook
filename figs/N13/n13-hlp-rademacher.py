"""N13, Chapter 5, fig:hlp-rademacher. The first four Rademacher functions.

r_j is 1 on the first half of each dyadic interval of length 2^(1-j) and -1 on the second half, which is the sign that belongs
to the binary digit j of x. The program checks that the four functions are orthonormal and that the integral of each
product of different ones is 0, by the 16 values on the dyadic intervals of length 1/16.
"""

from fractions import Fraction
from itertools import combinations
from math import prod

from mhb.figlib import FULL, figure


def r(j, x):
    return 1 - 2 * (int(x * 2 ** j) % 2)


X = [Fraction(2 * i + 1, 32) for i in range(16)]
for m in range(1, 5):
    for js in combinations(range(1, 5), m):
        assert sum(prod(r(j, x) for j in js) for x in X) == 0
for j in range(1, 4):
    for i in range(2 ** j):
        a = Fraction(i, 2 ** j)
        h = Fraction(1, 2 ** (j + 1))
        assert r(j, a) == r(j, a + h) and r(j + 1, a) == 1 and r(j + 1, a + h) == -1

ALT = ("Four step functions over [0, 1], one below the other. The first is 1 on the left half and -1 on the right half. "
       "Each next one changes its sign twice as often, and the fourth has 16 steps.")


@figure("n13-hlp-rademacher", size=(FULL * 0.95, 2.5), aspect="auto", alt=ALT)
def rademacher(c):
    for j in range(1, 5):
        y = 2.6 * (4 - j)
        c.path([(0, y), (1, y)], color="muted", width=0.5)
        for i in range(2 ** j):
            a, b, v = i / 2 ** j, (i + 1) / 2 ** j, y + 0.8 * (1 - 2 * (i % 2))
            c.path([(a, v), (b, v)], color="accent", width=1.4)
            if i:
                c.path([(a, y - 0.8), (a, y + 0.8)], color="muted", width=0.4, dash="dashed")
        c.label((0, y), f"r_{j}", pos="left", gap=6)
    for k in range(5):
        c.label((k / 4, -1.1), ["0", r"\frac14", r"\frac12", r"\frac34", "1"][k], pos="below", size="footnotesize", gap=2)
    c.path([(0, -1.1), (1, -1.1)], color="ink", width=0.6)
    for k in range(5):
        c.path([(k / 4, -1.1), (k / 4, -0.98)], color="ink", width=0.6)
