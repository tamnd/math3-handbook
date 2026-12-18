"""A6, Chapter 4, fig:pidm-sublattices. The seven subgroups of index 4 in Z^2.

The program lists the Hermite bases (a, b), (0, d) with ad = 4 and 0 <= b < d, checks that there are sigma(4) = 7,
checks by a search over the points of a box that the seven subgroups are different and each has 4 cosets there,
and finds each quotient from the Smith normal form of the basis matrix: d_1 = gcd(a, b, d) and d_2 = 4 / d_1. Only
2 Z^2 has d_1 = 2, so it is the only one with quotient Z/2 + Z/2.
"""

from math import gcd

from mhb.figlib import FULL, figure

HB = [(a, b, d) for a in (1, 2, 4) for d in (1, 2, 4) if a * d == 4 for b in range(d)]
assert len(HB) == 7 == sum(k for k in range(1, 5) if 4 % k == 0)


def member(h, p):
    a, b, d = h
    x, y = p
    return x % a == 0 and (y - (x // a) * b) % d == 0


BOX = [(x, y) for x in range(8) for y in range(8)]
SETS = [frozenset(p for p in BOX if member(h, p)) for h in HB]
assert len(set(SETS)) == 7 and all(len(s) == 16 for s in SETS)


def quotient(h):
    a, b, d = h
    d1 = gcd(gcd(a, b), d)
    return (d1, 4 // d1)


Q = [quotient(h) for h in HB]
assert Q.count((2, 2)) == 1 and Q.count((1, 4)) == 6 and HB[Q.index((2, 2))] == (2, 0, 2)
ORDER = [(1, 0, 4), (1, 1, 4), (1, 2, 4), (2, 0, 2), (1, 3, 4), (2, 1, 2), (4, 0, 1)]
assert sorted(ORDER) == sorted(HB) and ORDER[3] == (2, 0, 2)

W = 4
PTS = [(x, y) for x in range(W + 1) for y in range(W + 1)]

ALT = ("Seven small panels in a row, each showing the integer points with x and y from 0 to 4, with the points of one "
       "subgroup of index 4 drawn larger. Under each panel are its Hermite basis and its quotient: (1, 0), (0, 4), "
       "Z/4; (1, 1), (0, 4), Z/4; (1, 2), (0, 4), Z/4; (2, 0), (0, 2), Z/2 plus Z/2, in the middle and coloured; "
       "(1, 3), (0, 4), Z/4; (2, 1), (0, 2), Z/4; (4, 0), (0, 1), Z/4.")


@figure("a6-pidm-sublattices", size=(FULL, 1.9), panels=7, cols=7, alt=ALT)
def sublattices(*cs):
    for c, h in zip(cs, ORDER):
        a, b, d = h
        mid = quotient(h) == (2, 2)
        color = "series2" if mid else "series1"
        for p in PTS:
            big = member(h, p)
            c.point(p, r=1.8 if big else 0.7, color=color if big else "muted")
        c.label((W / 2, -1.0), f"({a}, {b})", pos="center", size="scriptsize", gap=0)
        c.label((W / 2, -2.2), f"(0, {d})", pos="center", size="scriptsize", gap=0)
        q = r"\mathbb{Z}/2 \oplus \mathbb{Z}/2" if mid else r"\mathbb{Z}/4"
        c.label((W / 2, -3.6), q, pos="center", size="scriptsize", gap=0, color=color)
