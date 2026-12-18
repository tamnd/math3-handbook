"""F6, Chapter 4, fig:yon-down-sets. The divisors of 12 and their down-sets.

Left: the divisors of 12 ordered by divisibility. Right: the down-sets of this poset, the sets D with y ∈ D whenever
y divides an element of D, ordered by inclusion, with an edge for each inclusion that adds one element. The six down-sets
↓x, in the accent colour, form a copy of the left poset. The program lists all subsets that are down-sets, checks that
there are 10, and checks that x divides x' exactly when ↓x ⊆ ↓x'.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

from _f6 import Diagram

D = (1, 2, 3, 4, 6, 12)


def leq(x, y):
    return y % x == 0


def down(x):
    return frozenset(y for y in D if leq(y, x))


subsets = [frozenset(c) for k in range(len(D) + 1) for c in combinations(D, k)]
downs = [S for S in subsets if all(y in S for x in S for y in D if leq(y, x))]
assert len(downs) == 10
principal = {down(x): x for x in D}
assert len(principal) == 6 and all(S in downs for S in principal)
for x in D:
    for y in D:
        assert leq(x, y) == (down(x) <= down(y))

ALT = ("Left: the divisors of 12 as a diagram, 1 at the bottom, 2 and 3 above it, 4 and 6 above them, 12 at the top. "
       "Right: ten sets of divisors, from the empty set at the bottom to all six divisors at the top, with edges for "
       "inclusions; the six sets of the form down-set of x are in the accent colour.")

LEFT = {1: (0.6, 0.0), 2: (0.0, 0.9), 3: (1.2, 0.9), 4: (0.0, 1.8), 6: (1.2, 1.8), 12: (0.6, 2.7)}


RIGHT = {(): (0.0, 0.0), (1,): (0.0, 0.7), (1, 2): (-0.9, 1.4), (1, 3): (0.9, 1.4), (1, 2, 4): (-0.9, 2.1),
         (1, 2, 3): (0.9, 2.1), (1, 2, 3, 4): (-0.9, 2.8), (1, 2, 3, 6): (0.9, 2.8), (1, 2, 3, 4, 6): (0.0, 3.5),
         D: (0.0, 4.2)}
assert set(RIGHT) == {tuple(sorted(S)) for S in downs}


def name(S):
    if not S:
        return r"\varnothing"
    return r"\{" + ",".join(str(x) for x in sorted(S)) + r"\}"


def key(S):
    return "D" + "-".join(str(x) for x in sorted(S))


@figure("f6-yon-down-sets", size=(FULL, 3.0), panels=2, ratios=(1.0, 1.4), alt=ALT)
def down_sets(a, b):
    d = Diagram(a)
    for x, p in LEFT.items():
        d.obj(str(x), p, str(x))
    for x in D:
        for y in D:
            if x != y and leq(x, y) and not any(z not in (x, y) and leq(x, z) and leq(z, y) for z in D):
                d.arr(str(x), str(y), "", color="muted")
    a.caption = "divisors of 12"
    e = Diagram(b, size="scriptsize")
    for S in downs:
        e.obj(key(S), RIGHT[tuple(sorted(S))], name(S), color="accent" if S in principal else "ink")
    for S in downs:
        for T in downs:
            if S < T and len(T) == len(S) + 1:
                e.arr(key(S), key(T), "", color="muted")
    b.caption = "its 10 down-sets"
