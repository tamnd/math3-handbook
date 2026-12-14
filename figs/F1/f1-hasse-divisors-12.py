"""F1, Chapter 6, fig:hasse-divisors-12. The Hasse diagram of the divisors of 12, ordered by divisibility.

Each divisor stands at a height equal to the number of its prime factors (counted with repeats), and a line joins a
below b when b covers a. The method: the program finds the cover pairs from the order (a divides b, a != b, and no c
strictly between) and checks that there are seven of them.
"""

from mhb.figlib import figure

D = [d for d in range(1, 13) if 12 % d == 0]


def le(a, b):
    return b % a == 0


COVERS = [(a, b) for a in D for b in D if a != b and le(a, b) and not any(
    c not in (a, b) and le(a, c) and le(c, b) for c in D)]
assert sorted(COVERS) == [(1, 2), (1, 3), (2, 4), (2, 6), (3, 6), (4, 12), (6, 12)]

HEIGHT = {1: 0, 2: 1, 3: 1, 4: 2, 6: 2, 12: 3}
X = {1: 0.5, 2: 0.0, 3: 1.0, 4: -0.5, 6: 0.5, 12: 0.0}
S = 0.75

ALT = ("Six dots in four levels. At the bottom 1; above it 2 and 3; above those 4 and 6; at the top 12. Lines join 1 "
       "to 2 and 3, 2 to 4 and 6, 3 to 6, and 4 and 6 to 12.")


@figure("f1-hasse-divisors-12", size=(1.9, 2.6), alt=ALT)
def hasse(c):
    P = {d: (X[d], S * HEIGHT[d]) for d in D}
    for a, b in COVERS:
        c.segment(P[a], P[b], color="ink")
    for d in D:
        c.point(P[d], str(d), pos="right")
