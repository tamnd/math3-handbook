"""A4, Chapter 5, fig:pring-opening. Gauss's lemma read modulo 2, 3 and 5.

The polynomials f = 6x^2 + 10x + 15 and g = 10x + 3 are primitive, and so is their product
fg = 60x^3 + 118x^2 + 180x + 45. Each row reduces the three polynomials modulo one prime. A cell holds a coefficient
modulo p, leading coefficient first, and the cells that are not zero are shaded. The program multiplies f and g,
reduces modulo each prime, and checks that each reduction of f, g and fg has a nonzero cell, with the reduction of fg
equal to the product of the reductions.
"""

from math import gcd
from functools import reduce

from mhb.figlib import FULL, figure, tint

F = [6, 10, 15]          # leading coefficient first
G = [10, 3]


def mul(a, b, m=None):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return [v % m for v in r] if m else r


FG = mul(F, G)
assert FG == [60, 118, 180, 45]
assert reduce(gcd, F) == reduce(gcd, G) == reduce(gcd, FG) == 1
PRIMES = [2, 3, 5]
ROWS = {}
for p in PRIMES:
    f, g, fg = [v % p for v in F], [v % p for v in G], [v % p for v in FG]
    assert any(f) and any(g) and any(fg) and fg == mul(f, g, p)
    ROWS[p] = (f, g, fg)
assert ROWS[2] == ([0, 0, 1], [0, 1], [0, 0, 0, 1])
assert ROWS[3] == ([0, 1, 0], [1, 0], [0, 1, 0, 0])
assert ROWS[5] == ([1, 0, 0], [0, 3], [0, 3, 0, 0])

ALT = ("Three rows, for the primes 2, 3 and 5, and three groups of cells, for f = 6x^2 + 10x + 15, g = 10x + 3 and "
       "their product 60x^3 + 118x^2 + 180x + 45. Each cell holds a coefficient modulo the prime, leading coefficient "
       "first. Modulo 2 the rows read 0 0 1, 0 1 and 0 0 0 1. Modulo 3 they read 0 1 0, 1 0 and 0 1 0 0. Modulo 5 "
       "they read 1 0 0, 0 3 and 0 3 0 0. The nonzero cells are shaded, and each group has at least one in each row.")

S = 0.55


@figure("a4-pring-opening", size=(FULL, 1.9), alt=ALT)
def opening(c):
    starts = [1.1, 3.4, 5.1]
    names = [r"\bar f", r"\bar g", r"\overline{fg}"]
    sources = ["6x^2 + 10x + 15", "10x + 3", "60x^3 + \\dots + 45"]
    for k, x0 in enumerate(starts):
        n = len(ROWS[2][k])
        c.label((x0 + n * S / 2, 1.0), names[k], pos="above", size="footnotesize")
        c.label((x0 + n * S / 2, 0.62), sources[k], pos="above", size="scriptsize", color="muted")
    for r, p in enumerate(PRIMES):
        y = -r * S
        c.label((0.85, y + S / 2), f"p = {p}", pos="left", size="footnotesize")
        for k, x0 in enumerate(starts):
            for i, v in enumerate(ROWS[p][k]):
                x = x0 + i * S
                c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4,
                       fill=tint("accent", 0.35) if v else None)
                c.label((x + S / 2, y + S / 2), str(v), pos="center", size="footnotesize", gap=0)
