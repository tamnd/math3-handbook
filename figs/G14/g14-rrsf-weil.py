"""G14, Chapter 7, fig:rrsf-weil. The numbers of points of the curves y^2 = x^3 + ax + b over F_p for 5 <= p <= 47."""

from math import isqrt

import numpy as np

from mhb.figlib import FULL, figure

PRIMES = [p for p in range(5, 48) if all(p % d for d in range(2, p))]


def counts(p):
    roots = [0] * p
    for y in range(p):
        roots[y * y % p] += 1
    return {1 + sum(roots[(x ** 3 + a * x + b) % p] for x in range(p))
            for a in range(p) for b in range(p) if (4 * a ** 3 + 27 * b * b) % p}


DATA = {p: counts(p) for p in PRIMES}
for p, found in DATA.items():
    m = isqrt(4 * p)
    assert found == set(range(p + 1 - m, p + 2 + m))                 # each number that the bound allows
assert 9 in DATA[5] and min(DATA[5]) == 2 and max(DATA[5]) == 10

ALT = ("The prime p goes to the right, from 5 to 47, and the number N of points goes up. Over each prime there is a column "
       "of dots, one for each whole number between two dashed curves p + 1 plus and minus 2 times the square root of p. "
       "The columns get longer with p. A thin line in the middle is N = p + 1.")


@figure("g14-rrsf-weil", size=(FULL, 3.1), aspect="auto", alt=ALT)
def weil(c):
    c.arrow((0, 0), (51, 0), color="muted", width=0.8)
    c.arrow((0, 0), (0, 68), color="muted", width=0.8)
    c.label((51, 0), "p", pos="right", size="small", color="muted")
    c.label((0, 68), "N", pos="above", size="small", color="muted")
    for p in PRIMES:
        c.tick((p, 0), color="muted")
        c.label((p, -1), str(p), pos="below", size="footnotesize")
    for n in range(10, 61, 10):
        c.tick((0, n), direction=(1, 0), color="muted")
        c.label((-0.3, n), str(n), pos="left", size="footnotesize")
    x = np.linspace(4, 49, 121)
    c.segment((4, 5), (49, 50), color="muted", width=0.8)
    for sign in (1, -1):
        c.polyline([(u, u + 1 + sign * 2 * np.sqrt(u)) for u in x], color="series2", width=1.2, dash="dashed")
    for p, found in DATA.items():
        for n in found:
            c.point((p, n), color="series1", r=1.7)
    c.label((30, 42.9), r"p + 1 + 2\sqrt{p}", pos="above left", size="small", color="series2")
    c.label((40, 27.5), r"p + 1 - 2\sqrt{p}", pos="below right", size="small", color="series2")
