"""F6, Chapter 8, fig:mnd-closure. The closure of a topology on 3 points, as a monad on the poset of the 8 subsets.

The space X = {a, b, c} has the open sets ∅, {a}, {b}, {a, b} and X, so its closed sets are X, {b, c}, {a, c}, {c}
and ∅. The poset of subsets is drawn by its Hasse diagram, with the closed sets in colour, and a dashed arrow goes from
each of the 3 sets that are not closed to its closure. The unit is A ⊆ cl(A) and the multiplication is
cl(cl(A)) ⊆ cl(A). The program checks that cl is monotone with these two properties, and that the algebras, the sets A
with cl(A) ⊆ A, are the 5 closed sets.
"""

from itertools import chain, combinations

from mhb.figlib import FULL, figure

from _f6 import Diagram

X = frozenset("abc")
P = [frozenset(c) for c in chain.from_iterable(combinations("abc", k) for k in range(4))]
opens = [frozenset(), frozenset("a"), frozenset("b"), frozenset("ab"), X]
assert all(U | V in opens and U & V in opens for U in opens for V in opens)
closed = [X - U for U in opens]


def cl(A):
    least = [C for C in closed if A <= C]
    m = min(least, key=len)
    assert all(m <= C for C in least)
    return m


assert all(cl(A) <= cl(B) for A in P for B in P if A <= B)          # T is a functor on the poset
assert all(A <= cl(A) for A in P)                                   # the unit
assert all(cl(cl(A)) <= cl(A) for A in P)                           # the multiplication
algebras = [A for A in P if cl(A) <= A]
assert len(algebras) == 5 and set(algebras) == set(closed)
moved = [A for A in P if cl(A) != A]
assert len(moved) == 3
assert {A: cl(A) for A in moved} == {frozenset("a"): frozenset("ac"), frozenset("b"): frozenset("bc"),
                                     frozenset("ab"): X}


def name(A):
    return r"\varnothing" if not A else "".join(sorted(A))


def place(A):
    dx = {"a": -1.0, "b": 0.0, "c": 1.0}
    if len(A) in (0, 3):
        return (0.0, 0.8 * len(A))
    if len(A) == 1:
        return (dx[next(iter(A))], 0.8)
    (missing,) = X - A
    return (-dx[missing], 1.6)


ALT = ("The cube of the subsets of {a, b, c}, with the empty set, c, ac, bc and abc coloured as closed. Dashed arrows "
       "go from a to ac, from b to bc and from ab to abc.")


@figure("f6-mnd-closure", size=(FULL, 2.2), alt=ALT)
def closure(c):
    d = Diagram(c, size="footnotesize")
    for A in P:
        d.obj(name(A), place(A), name(A), color="accent" if A in closed else "ink")
    for A in P:
        for B in P:
            if A < B and len(B) == len(A) + 1:
                d.arr(name(A), name(B), "", color="muted")
    d.arr("a", "ac", "", bend=0.35, dash="dashed", color="accent")
    d.arr("b", "bc", "", bend=-0.35, dash="dashed", color="accent")
    d.arr("ab", "abc", "", bend=0.3, dash="dashed", color="accent")
