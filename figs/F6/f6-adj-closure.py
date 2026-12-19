"""F6, Chapter 6, fig:adj-closure. The Kuratowski closure of the subsets of a 3-point space, as a closure operator.

The space X = {1, 2, 3} has the open sets ∅, {1}, {1, 2} and X, so its closed sets are X, {2, 3}, {3} and ∅. Left:
the subsets of X by their Hasse diagram, with the closed sets marked. Right: each subset A, on the left, has an arrow
to its closure cl(A), on the right. The closure is the left adjoint of the inclusion of the closed sets into all
subsets: cl(A) ⊆ C exactly when A ⊆ C, for each closed C. The program computes cl(A) as the least closed set that
contains A, checks the adjunction for all pairs, and checks that cl is monotone, extensive and idempotent, with
cl(∅) = ∅ and cl(A ∪ B) = cl(A) ∪ cl(B).
"""

from itertools import chain, combinations

from mhb.figlib import FULL, figure

from _f6 import Diagram

X = frozenset({1, 2, 3})
P = [frozenset(c) for c in chain.from_iterable(combinations(sorted(X), k) for k in range(4))]
opens = [frozenset(), frozenset({1}), frozenset({1, 2}), X]
closed = [X - U for U in opens]


def cl(A):
    least = [C for C in closed if A <= C]
    m = min(least, key=len)
    assert all(m <= C for C in least)                  # the least closed set exists: it is the meet
    return m


assert all((cl(A) <= C) == (A <= C) for A in P for C in closed)
assert all(A <= cl(A) and cl(cl(A)) == cl(A) for A in P)
assert all(cl(A) <= cl(B) for A in P for B in P if A <= B)
assert cl(frozenset()) == frozenset() and all(cl(A | B) == cl(A) | cl(B) for A in P for B in P)
assert {A: cl(A) for A in P if len(A) == 1} == {frozenset({1}): X, frozenset({2}): frozenset({2, 3}),
                                                frozenset({3}): frozenset({3})}


def name(A):
    return r"\varnothing" if not A else "".join(str(x) for x in sorted(A))


def place(A):
    dx = {1: -1.0, 2: 0.0, 3: 1.0}
    if len(A) in (0, 3):
        return (0.0, 0.8 * len(A))
    if len(A) == 1:
        return (dx[next(iter(A))], 0.8)
    (missing,) = X - A
    return (-dx[missing], 1.6)


ALT = ("Left: the cube of the subsets of {1, 2, 3}, with the empty set, 3, 23 and 123 marked as closed. Right: the "
       "eight subsets in a column on the left and the four closed sets in a column on the right, with an arrow from "
       "each subset to its closure.")


@figure("f6-adj-closure", size=(FULL, 2.4), panels=2, alt=ALT)
def closure(a, b):
    d = Diagram(a)
    for A in P:
        d.obj(name(A), place(A), name(A), color="accent" if A in closed else "ink")
    for A in P:
        for B in P:
            if A < B and len(B) == len(A) + 1:
                d.arr(name(A), name(B), "", color="muted")
    a.caption = "the closed sets"
    e = Diagram(b)
    order = sorted(P, key=lambda A: (len(cl(A)), len(A), sorted(A)))
    for i, A in enumerate(order):
        e.obj("s" + name(A), (0.0, 2.1 - 0.3 * i), name(A))
    ys = {}
    for C in closed:
        rows = [2.1 - 0.3 * i for i, A in enumerate(order) if cl(A) == C]
        ys[C] = sum(rows) / len(rows)
        e.obj("c" + name(C), (1.8, ys[C]), name(C), color="accent")
    for A in order:
        e.arr("s" + name(A), "c" + name(cl(A)), "", color="muted")
    b.caption = r"$A \mapsto \mathrm{cl}(A)$"
