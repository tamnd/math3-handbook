"""A4, Chapter 1, fig:rng-units-zn. The units and the zero divisors of Z/n for n = 2, ..., 30, one row for each n.

The row of n has n cells, for the elements 0, 1, ..., n - 1. A cell is shaded light for a unit, dark for a zero
divisor, and grey for 0. The rows of the primes have no zero divisor, and the columns 1 and n - 1 are always units.
The program sorts each element by its products, as alg:rng-classify does, and checks that a nonzero element is a unit
exactly when it is prime to n, and a zero divisor otherwise.
"""

from math import gcd

from mhb.figlib import FULL, figure, tint

NMAX = 30
ROWS = list(range(2, NMAX + 1))


def kind(a, n):
    if a == 0:
        return 0
    unit = any(a * b % n == 1 for b in range(n))
    zd = any(a * b % n == 0 for b in range(1, n))
    assert unit != zd and unit == (gcd(a, n) == 1)
    return 1 if unit else 2


K = {n: [kind(a, n) for a in range(n)] for n in ROWS}
PRIMES = [n for n in ROWS if all(n % d for d in range(2, n))]
assert [n for n in ROWS if 2 not in K[n]] == PRIMES
COL = {0: tint("ink", 0.7), 1: tint("series1", 0.7), 2: tint("series2", 0.35)}
S = 0.17     # the side of a cell

ALT = ("A staircase of 29 rows of small squares, one row for each n from 2 to 30, with n squares in the row of n. "
       "The first square of each row, for 0, is grey. The other squares are light for the units and dark for the "
       "zero divisors. The rows of the primes 2, 3, 5, 7, 11, 13, 17, 19, 23 and 29 have no dark square, and in the "
       "even rows the squares of 2, 4, 6 and so on are all dark, some with dark neighbours.")


@figure("a4-rng-units-zn", size=(FULL, 3.4), alt=ALT)
def units(c):
    for r, n in enumerate(ROWS):
        y = -r * S
        c.label((-0.12, y + S / 2), str(n), pos="left", size="tiny", gap=0)
        for a in range(n):
            x = a * S
            c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="white", width=0.3,
                   fill=COL[K[n][a]])
    for a in range(0, NMAX, 5):
        c.label(((a + 0.5) * S, S), str(a), pos="above", size="tiny", gap=1)
    y = -len(ROWS) * S - 0.25
    for i, (k, name) in enumerate([(1, "unit"), (2, "zero divisor"), (0, "zero")]):
        x = 1.2 + 1.5 * i
        c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="white", width=0.3, fill=COL[k])
        c.text((x + S + 0.08, y + S / 2), name, pos="right", size="scriptsize")
