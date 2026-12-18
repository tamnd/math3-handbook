"""F6, Chapter 3, fig:eqv-boolean. The inverse image of a map is a homomorphism of Boolean algebras.

The map f: {1, 2, 3} → {a, b} has f(1) = f(2) = a and f(3) = b. Its inverse image sends P({a, b}), drawn as a
square, to P({1, 2, 3}), drawn as a cube; the accent arrows show {a} ↦ {1, 2} and {b} ↦ {3}. The program checks
that f^{-1} keeps ∩, ∪, the complement, ∅ and the whole set. Then it tests every function from P({a, b}) to
P({1, 2, 3}), 8^4 of them, and finds 8 homomorphisms, the inverse images of the 2^3 maps {1, 2, 3} → {a, b}.
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure

from _f6 import Diagram

X, Y = (1, 2, 3), ("a", "b")


def subsets(xs):
    return [frozenset(c) for k in range(len(xs) + 1) for c in combinations(xs, k)]


PX, PY = subsets(X), subsets(Y)


def is_hom(h):
    return (h[frozenset()] == frozenset() and h[frozenset(Y)] == frozenset(X)
            and all(h[s & t] == h[s] & h[t] and h[s | t] == h[s] | h[t] for s in PY for t in PY)
            and all(h[frozenset(Y) - s] == frozenset(X) - h[s] for s in PY))


def inverse_image(f):
    return {t: frozenset(x for x in X if f[x] in t) for t in PY}


f = {1: "a", 2: "a", 3: "b"}
assert is_hom(inverse_image(f))
assert inverse_image(f)[frozenset("a")] == {1, 2} and inverse_image(f)[frozenset("b")] == {3}
homs = [h for h in (dict(zip(PY, v)) for v in product(PX, repeat=len(PY))) if is_hom(h)]
maps = [dict(zip(X, v)) for v in product(Y, repeat=len(X))]
assert len(homs) == 8 == len(maps)
assert all(inverse_image(g) in homs for g in maps)

ALT = ("On the left, a square: the empty set at the bottom, a and b at the sides, a b at the top. On the right, a "
       "cube of the subsets of 1 2 3, from the empty set at the bottom to 1 2 3 at the top. Accent arrows go from a "
       "to 1 2 and from b to 3.")


def name(s):
    return "\\varnothing" if not s else "\\{" + ", ".join(str(x) for x in sorted(s)) + "\\}"


@figure("f6-eqv-boolean", size=(FULL, 2.2), alt=ALT)
def boolean(c):
    d = Diagram(c)
    square = {frozenset(): (0.8, 0.0), frozenset("a"): (0.0, 1.2), frozenset("b"): (1.6, 1.2),
              frozenset("ab"): (0.8, 2.4)}
    for s, p in square.items():
        d.obj("Y" + "".join(sorted(s)), p, name(s))
    for s, t in combinations(square, 2):
        if s < t and len(t) == len(s) + 1:
            d.arr("Y" + "".join(sorted(s)), "Y" + "".join(sorted(t)), "", color="muted")
    cube = {}
    for s in PX:
        k = len(s)
        row = [u for u in PX if len(u) == k]
        i = row.index(s)
        cube[s] = (4.6 + 1.3 * (i - (len(row) - 1) / 2), 0.8 * k)
    for s, p in cube.items():
        d.obj("X" + "".join(map(str, sorted(s))), p, name(s))
    for s, t in combinations(PX, 2):
        if s < t and len(t) == len(s) + 1:
            d.arr("X" + "".join(map(str, sorted(s))), "X" + "".join(map(str, sorted(t))), "", color="muted")
    d.arr("Ya", "X12", "", color="accent", bend=0.12)
    d.arr("Yb", "X3", "", color="accent", bend=-0.24)
