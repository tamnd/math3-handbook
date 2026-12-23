"""T5, Chapter 12, fig:lhmk-product. The Hilbert symbols (a, b)_v of eight pairs, by a search for zeros of
z^2 = a x^2 + b y^2 modulo a high power of the prime.
"""

from math import gcd

from mhb.figlib import FULL, figure

PLACES = [2, 3, 5, 7, 11, 0]
PAIRS = [(-1, -1), (3, -1), (3, 5), (3, 7), (6, 35), (-11, -3), (5, 11), (-1, -21)]
BAD = [{0, 2}, {2, 3}, {3, 5}, {2, 7}, {3, 7}, {0, 11}, set(), {0, 2, 3, 7}]


def symbol(a, b, p):
    """1 if there is a primitive zero modulo p^3 (modulo 2^5 for p = 2). The numbers a and b are squarefree."""
    if p == 0:
        return -1 if a < 0 and b < 0 else 1
    m = 32 if p == 2 else p ** 3
    squares, units = set(), set()
    for z in range(m):
        (units if z % p else squares).add(z * z % m)
    both = squares | units
    for x in both:
        for y in both:
            r = (a * x + b * y) % m
            if r in units or (r in squares and (x in units or y in units)):
                return 1
    return -1


ROWS = [[symbol(a, b, p) for p in PLACES] for a, b in PAIRS]
for (a, b), row, bad in zip(PAIRS, ROWS, BAD):
    assert gcd(a, 4) < 4 and gcd(b, 4) < 4
    assert {p for p, s in zip(PLACES, row) if s == -1} == bad and len(bad) % 2 == 0

ALT = ("A table with eight rows and the columns 2, 3, 5, 7, 11 and infinity. Filled boxes with -1: for (-1,-1) at 2 and "
       "infinity, for (3,-1) at 2 and 3, for (3,5) at 3 and 5, for (3,7) at 2 and 7, for (6,35) at 3 and 7, for (-11,-3) "
       "at 11 and infinity, for (5,11) none, for (-1,-21) at 2, 3, 7 and infinity. A last column counts them.")


@figure("t5-lhmk-product", size=(FULL * 0.9, 2.9), aspect="auto", alt=ALT)
def plot(c):
    n = len(PAIRS)
    c.view(-1.75, 7.9, -0.1, n + 1.0)
    for i, row in enumerate(ROWS):
        y = n - 1 - i
        for j, s in enumerate(row):
            if s == -1:
                c.region([(j, y), (j + 1, y), (j + 1, y + 1), (j, y + 1)], color="accent")
            c.label((j + 0.5, y + 0.5), str(s), pos="center", size="footnotesize",
                    color="ink" if s == -1 else "muted", gap=0)
        c.label((-0.15, y + 0.5), f"({PAIRS[i][0]}, {PAIRS[i][1]})", pos="left", size="footnotesize", gap=0)
        c.label((6.95, y + 0.5), str(row.count(-1)), pos="center", size="footnotesize", gap=0)
    for j, p in enumerate(PLACES):
        c.label((j + 0.5, n + 0.45), str(p) if p else r"\infty", pos="center", size="footnotesize", gap=0)
    c.text((6.95, n + 0.45), "count", pos="center", size="footnotesize", gap=0)
    for k in range(7):
        c.segment((k, 0), (k, n), color="ink", width=0.5)
    for k in range(n + 1):
        c.segment((0, k), (6, k), color="ink", width=0.5)
