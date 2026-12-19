"""F6, Chapter 5, fig:lim-filtered. The chain of groups (1/n!)Z and its union Q.

Four rows, for n = 1, 2, 3, 4: the points of (1/n!)Z in the interval [0, 1], that is 0, 1/n!, ..., 1. Each row is
contained in the next, and the union of the chain is Q. The program checks that (1/n!)Z ⊆ (1/(n+1)!)Z for n ≤ 6,
that every fraction p/q with 1 ≤ q ≤ 30 lies in (1/q!)Z, and it computes the colimit of the chain of the finite sets
of the rows in Set by union-find: the classes are the 25 points of the last row, so the colimit is their union.
"""

from fractions import Fraction
from math import factorial

from mhb.figlib import FULL, figure

ROWS = (1, 2, 3, 4)


def row(n):
    m = factorial(n)
    return [Fraction(k, m) for k in range(m + 1)]


assert all(set(row(n)) <= set(row(n + 1)) for n in range(1, 7))
assert all((Fraction(p, q) * factorial(q)).denominator == 1 for q in range(1, 31) for p in range(-q, 2 * q))
elems = [(n, x) for n in ROWS for x in row(n)]
parent = {e: e for e in elems}


def find(e):
    while parent[e] != e:
        e = parent[e]
    return e


for n, x in elems:
    if n < ROWS[-1]:
        parent[find((n, x))] = find((n + 1, x))     # the inclusion of row n in row n + 1
assert len({find(e) for e in elems}) == len(row(4)) == 25

ALT = ("Four horizontal rows of dots over the interval from 0 to 1. The bottom row has 2 dots, at 0 and 1; the next "
       "has 3, the halves; the next has 7, the sixths; the top row has 25, the 24ths. Each row is labelled 1 over n "
       "factorial times Z.")


@figure("f6-lim-filtered", size=(FULL, 1.8), alt=ALT)
def filtered(c):
    W = 4.0
    for k, n in enumerate(ROWS):
        y = 0.4 * k
        c.segment((0.0, y), (W, y), color="light")
        for x in row(n):
            c.point((W * float(x), y), color="accent" if n == ROWS[-1] else "ink", r=1.5)
        c.label((-0.15, y), rf"\tfrac{{1}}{{{n}!}}\mathbb{{Z}}", pos="left", size="small")
    for x, t in ((0.0, "0"), (0.5, r"\tfrac{1}{2}"), (1.0, "1")):
        c.label((W * x, -0.05), t, pos="below", size="scriptsize")
