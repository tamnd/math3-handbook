"""G26, Chapter 4, fig:fltc-gale. The 14 facets of the cyclic polytope C(7, 4).

The program lists the 4-sets S of {1, ..., 7} that satisfy Gale's evenness condition: between any two numbers outside
S, an even number of elements of S lie. It checks that there are 14 of them, the number n(n - 3)/2 for n = 7, and
that they are exactly the unions of two disjoint pairs of neighbours {i, i + 1}, with 7 and 1 counted as neighbours.
Each small picture shows one facet as two thick links between neighbours on a circle.
"""

from itertools import combinations
from math import cos, pi, sin

from mhb.figlib import FULL, figure

N, D = 7, 4


def gale(s):
    out = [i for i in range(1, N + 1) if i not in s]
    return all(sum(1 for x in s if a < x < b) % 2 == 0 for a, b in combinations(out, 2))


FACETS = [set(s) for s in combinations(range(1, N + 1), D) if gale(set(s))]
assert len(FACETS) == N * (N - 3) // 2 == 14

PAIRS = [frozenset({i, i % N + 1}) for i in range(1, N + 1)]
UNIONS = {frozenset(a | b) for a, b in combinations(PAIRS, 2) if not a & b}
assert UNIONS == {frozenset(s) for s in FACETS}


def links(s):
    """The two pairs of neighbours whose union is s."""
    out = [p for p in PAIRS if p <= s]
    for a, b in combinations(out, 2):
        if not a & b and a | b == s:
            return [a, b]
    raise AssertionError(s)


def at(i, r=1.0):
    a = pi / 2 - 2 * pi * (i - 1) / N
    return (r * cos(a), r * sin(a))


ALT = ("Fourteen small pictures in two rows of seven. Each shows the numbers 1 to 7 in order around a circle, "
       "with dots on the circle. In each picture two thick segments join two pairs of neighbouring dots, and the "
       "four dots at their ends are filled; the other three dots are hollow. The pairs are 12 and 34, 12 and 45, "
       "12 and 56, 12 and 67, 23 and 45, and so on, with 7 and 1 also neighbours.")


STEP = 3.4  # the distance between the centres of two circles


@figure("g26-fltc-gale", size=(FULL, 1.6), alt=ALT)
def galefig(c):
    c.view(-1.75, 6 * STEP + 1.75, -STEP - 1.75, 1.75)
    order = sorted(FACETS, key=lambda s: sorted(s))
    for j, s in enumerate(order):
        o = ((j % 7) * STEP, -(j // 7) * STEP)

        def put(i, r=1.0):
            x, y = at(i, r)
            return (o[0] + x, o[1] + y)

        c.circle(o, 1.0, color="light", width=0.4)
        for pair in links(frozenset(s)):
            a, b = sorted(pair)
            c.segment(put(a), put(b), color="accent", width=2.0)
        for i in range(1, N + 1):
            c.point(put(i), hollow=i not in s, r=1.3)
            c.label(put(i, 1.45), str(i), pos="center", size="scriptsize")
