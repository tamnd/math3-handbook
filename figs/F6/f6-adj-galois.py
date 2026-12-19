"""F6, Chapter 6, fig:adj-galois. A Galois connection between two finite posets, with the closed elements marked.

The map f: {1, 2, 3} → {a, b, c} with f(1) = f(2) = a and f(3) = b gives the direct image f_* from the subsets of {1,
2, 3} to the subsets of {a, b, c}, and the inverse image f^* back. Each power set is drawn by its Hasse diagram, with
the inclusions going up. f_* is left adjoint to f^*. The marked sets on the left are the A with f^* f_* (A) = A, and
the marked sets on the right are the B with f_* f^* (B) = B. The program checks that f_*(A) ⊆ B exactly when A ⊆
f^*(B), for all 64 pairs, and that each side has 4 marked sets. It also checks that f_* is a bijection from the marked
sets on the left to those on the right, with inverse f^*.
"""

from itertools import chain, combinations

from mhb.figlib import FULL, figure

from _f6 import Diagram

X, Y = (1, 2, 3), ("a", "b", "c")
f = {1: "a", 2: "a", 3: "b"}


def subsets(S):
    return [frozenset(c) for c in chain.from_iterable(combinations(S, k) for k in range(len(S) + 1))]


PX, PY = subsets(X), subsets(Y)


def image(A):
    return frozenset(f[x] for x in A)


def preimage(B):
    return frozenset(x for x in X if f[x] in B)


assert all((image(A) <= B) == (A <= preimage(B)) for A in PX for B in PY)
left = [A for A in PX if preimage(image(A)) == A]
right = [B for B in PY if image(preimage(B)) == B]
assert set(left) == {frozenset(), frozenset({1, 2}), frozenset({3}), frozenset(X)}
assert set(right) == {frozenset(), frozenset("a"), frozenset("b"), frozenset("ab")}
assert sorted(map(sorted, (image(A) for A in left))) == sorted(map(sorted, right))
assert all(preimage(image(A)) == A for A in left) and all(image(preimage(B)) == B for B in right)


def place(A, S):
    """The place of a subset in the Hasse diagram of a cube: the rank goes up, the elements spread sideways."""
    dx = {S[0]: -1.0, S[1]: 0.0, S[2]: 1.0}
    if len(A) in (0, 3):
        return (0.0, 0.8 * len(A))
    if len(A) == 1:
        return (dx[next(iter(A))], 0.8)
    (missing,) = set(S) - A
    return (-dx[missing], 1.6)


def name(A):
    return r"\varnothing" if not A else "".join(str(x) for x in sorted(A))


def cube(c, S, marked, caption):
    d = Diagram(c)
    P = subsets(S)
    for A in P:
        d.obj(name(A), place(A, S), name(A), color="accent" if A in marked else "ink")
    for A in P:
        for B in P:
            if A < B and len(B) == len(A) + 1:
                d.arr(name(A), name(B), "", color="muted")
    c.caption = caption


ALT = ("Two cubes drawn as Hasse diagrams. Left: the subsets of {1, 2, 3}, with the empty set, 12, 3 and 123 marked. "
       "Right: the subsets of {a, b, c}, with the empty set, a, b and ab marked.")


@figure("f6-adj-galois", size=(FULL, 2.2), panels=2, alt=ALT)
def galois(a, b):
    cube(a, X, left, r"subsets of $\{1, 2, 3\}$")
    cube(b, Y, right, r"subsets of $\{a, b, c\}$")
