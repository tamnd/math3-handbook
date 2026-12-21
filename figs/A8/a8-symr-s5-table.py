"""A8, Chapter 8, fig:symr-s5-table. The character table of S_5.

The program computes xi^lambda on the classes of S_5 by counting the ways to put the cycles into the rows, and runs the
Gram-Schmidt process of the chapter over the partitions in decreasing lexicographic order, with exact fractions. It
checks that the rows are orthonormal and have integer values, that the degrees are 1, 4, 5, 6, 5, 4, 1, that the row
of lambda' is the sign times the row of lambda, and that only the row of (3, 1, 1) is 0 at the three odd classes.
"""

from fractions import Fraction
from math import factorial

from mhb.figlib import FULL, figure, tint

N = 5


def partitions(n, m=None):
    m = n if m is None else m
    if n == 0:
        return [()]
    return [(k,) + r for k in range(min(n, m), 0, -1) for r in partitions(n - k, k)]


def conjugate(lam):
    return tuple(sum(1 for x in lam if x > j) for j in range(lam[0]))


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


PARTS = partitions(N)
CLASSES = list(reversed(PARTS))
SIZES = [Fraction(factorial(N), z(rho)) for rho in CLASSES]
SIGN = [(-1) ** (N - len(rho)) for rho in CLASSES]


def inner(u, v):
    return sum(s * a * b for s, a, b in zip(SIZES, u, v)) / factorial(N)


CHI = {}
for lam in PARTS:
    v = [Fraction(xi(lam, rho)) for rho in CLASSES]
    for w in CHI.values():
        a = inner(v, w)
        v = [x - a * y for x, y in zip(v, w)]
    CHI[lam] = v
ROWS = [[int(x) for x in CHI[lam]] for lam in PARTS]
assert all(x.denominator == 1 for lam in PARTS for x in CHI[lam])
assert all(inner(CHI[a], CHI[b]) == (a == b) for a in PARTS for b in PARTS)
assert [r[0] for r in ROWS] == [1, 4, 5, 6, 5, 4, 1]
assert all(CHI[conjugate(lam)] == [s * x for s, x in zip(SIGN, CHI[lam])] for lam in PARTS)
ODD = [j for j, s in enumerate(SIGN) if s == -1]
assert len(ODD) == 3 and [lam for lam in PARTS if all(CHI[lam][j] == 0 for j in ODD)] == [(3, 1, 1)]
assert ROWS[3] == [6, 0, -2, 0, 0, 0, 1]

HEAD = ["1", r"(1\,2)", r"(1\,2)(3\,4)", r"(1\,2\,3)", r"(1\,2\,3)(4\,5)", r"(1\,2\,3\,4)", r"(1\,2\,3\,4\,5)"]
NAMES = ["(5)", "(4, 1)", "(3, 2)", "(3, 1, 1)", "(2, 2, 1)", "(2, 1^3)", "(1^5)"]
ALT = ("The character table of S_5 with columns for the classes of 1, (1 2), (1 2)(3 4), (1 2 3), (1 2 3)(4 5), "
       "(1 2 3 4) and (1 2 3 4 5). Rows: (5): 1 1 1 1 1 1 1. (4, 1): 4 2 0 1 -1 0 -1. (3, 2): 5 1 1 -1 1 -1 0. "
       "(3, 1, 1): 6 0 -2 0 0 0 1. (2, 2, 1): 5 -1 1 -1 -1 1 0. (2, 1^3): 4 -2 0 1 1 0 -1. (1^5): 1 -1 1 1 -1 -1 1. "
       "Positive cells have a blue tint and negative cells an orange tint, darker for larger values.")


@figure("a8-symr-s5-table", size=(FULL, 2.9), alt=ALT)
def table(c):
    w, h, x0 = 1.45, 0.5, 1.6
    for i, row in enumerate(ROWS):
        y = (6 - i) * h
        c.label((x0 - 0.15, y + h / 2), NAMES[i], pos="left", size="footnotesize")
        for j, v in enumerate(row):
            if v:
                col = "series1" if v > 0 else "series2"
                c.polygon([(x0 + j * w, y), (x0 + (j + 1) * w, y), (x0 + (j + 1) * w, y + h), (x0 + j * w, y + h)],
                          fill=tint(col, 0.9 - 0.08 * abs(v)), color="white", width=0.6, layer=0)
            c.label((x0 + (j + 0.5) * w, y + h / 2), str(v), pos="center", size="footnotesize")
    for j, name in enumerate(HEAD):
        c.label((x0 + (j + 0.5) * w, 7 * h + 0.22), name, pos="center", size="scriptsize")
    c.segment((x0, 7 * h), (x0 + 7 * w, 7 * h), color="muted", width=0.5)
    c.segment((x0, 0), (x0, 7 * h + 0.45), color="muted", width=0.5)
