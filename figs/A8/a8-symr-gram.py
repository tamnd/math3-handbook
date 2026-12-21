"""A8, Chapter 8, fig:symr-gram. The matrix of the inner products <xi^lambda, xi^mu> for the partitions of 5.

The program computes xi^lambda on the seven classes of S_5 by counting the ways to put the cycles into the rows, and
the inner products with the class sizes 5!/z_rho. It counts, for each pair, the matrices of nonnegative integers with
the row sums lambda and the column sums mu, and checks that the two numbers agree. It checks that the matrix is
symmetric, that the entry of (3, 2), (3, 2) is 3, and that the last row is the list of the degrees xi^mu(1).
"""

import math
from fractions import Fraction
from math import factorial

from mhb.figlib import FULL, figure, tint

N = 5


def partitions(n, m=None):
    m = n if m is None else m
    if n == 0:
        return [()]
    return [(k,) + r for k in range(min(n, m), 0, -1) for r in partitions(n - k, k)]


def z(lam):
    out = 1
    for k in set(lam):
        m = lam.count(k)
        out *= k ** m * factorial(m)
    return out


def xi(lam, rho):
    def go(j, room):
        if j == len(rho):
            return 1 if all(r == 0 for r in room) else 0
        tot = 0
        for i in range(len(room)):
            if room[i] >= rho[j]:
                room[i] -= rho[j]
                tot += go(j + 1, room)
                room[i] += rho[j]
        return tot
    return go(0, list(lam))


def matrices(rows, cols):
    if not rows:
        return 1 if all(c == 0 for c in cols) else 0
    tot = 0

    def fill(j, left, cols):
        nonlocal tot
        if j == len(cols):
            if left == 0:
                tot += matrices(rows[1:], cols)
            return
        for a in range(min(left, cols[j]) + 1):
            fill(j + 1, left - a, cols[:j] + [cols[j] - a] + cols[j + 1:])
    fill(0, rows[0], list(cols))
    return tot


PARTS = partitions(N)
SIZES = [Fraction(factorial(N), z(rho)) for rho in PARTS]
GRAM = [[sum(s * xi(a, r) * xi(b, r) for s, r in zip(SIZES, PARTS)) / factorial(N) for b in PARTS] for a in PARTS]
COUNT = [[matrices(list(a), list(b)) for b in PARTS] for a in PARTS]
assert all(GRAM[i][j] == COUNT[i][j] == COUNT[j][i] for i in range(7) for j in range(7))
assert COUNT[2][2] == 3 and COUNT[6] == [xi(b, (1,) * N) for b in PARTS] == [1, 5, 10, 20, 30, 60, 120]
MAX = COUNT[6][6]


def name(lam):
    return {(1,) * 5: "(1^5)", (2, 1, 1, 1): "(2, 1^3)"}.get(lam, "(" + ", ".join(map(str, lam)) + ")")


ALT = ("A 7 by 7 grid with the partitions (5), (4, 1), (3, 2), (3, 1, 1), (2, 2, 1), (2, 1^3), (1^5) along the rows "
       "and the columns. The rows read 1 1 1 1 1 1 1; 1 2 2 3 3 4 5; 1 2 3 4 5 7 10; 1 3 4 7 8 13 20; 1 3 5 8 11 18 "
       "30; 1 4 7 13 18 33 60; 1 5 10 20 30 60 120. Darker cells hold larger numbers.")


@figure("a8-symr-gram", size=(FULL, 2.9), alt=ALT)
def gram(c):
    w, h, x0 = 1.0, 0.5, 1.6
    for i in range(7):
        y = (6 - i) * h
        c.label((x0 - 0.15, y + h / 2), name(PARTS[i]), pos="left", size="footnotesize")
        for j in range(7):
            v = COUNT[i][j]
            k = 0.92 - 0.6 * math.log(v) / math.log(MAX)
            c.polygon([(x0 + j * w, y), (x0 + (j + 1) * w, y), (x0 + (j + 1) * w, y + h), (x0 + j * w, y + h)],
                      fill=tint("accent", k), color="white", width=0.6, layer=0)
            c.label((x0 + (j + 0.5) * w, y + h / 2), str(v), pos="center", size="footnotesize")
    for j in range(7):
        c.label((x0 + (j + 0.5) * w, 7 * h + 0.2), name(PARTS[j]), pos="center", size="scriptsize")
