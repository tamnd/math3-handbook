"""F6, Chapter 2, fig:fnt-power-set. The two power set functors on one map.

For f: X → Y the covariant power set functor gives f_*: P(X) → P(Y), the direct image, and the contravariant one
gives f^*: P(Y) → P(X), the inverse image. The program checks on all maps between sets with at most three elements
that (g ∘ f)_* = g_* ∘ f_* and (g ∘ f)^* = f^* ∘ g^*, and that both send identities to identities. It also checks the
values on the map f: {1, 2, 3} → {a, b} drawn in the middle: f_*{1, 2} = {a} and f^*{b} = {3}.
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure

from _f6 import Diagram


def subsets(xs):
    return [frozenset(c) for k in range(len(xs) + 1) for c in combinations(xs, k)]


def maps(xs, ys):
    return [dict(zip(xs, v)) for v in product(ys, repeat=len(xs))]


def image(f, s):
    return frozenset(f[x] for x in s)


def preimage(f, t):
    return frozenset(x for x in f if f[x] in t)


SETS = [tuple(range(n)) for n in range(4)]
for X, Y, Z in product(SETS, repeat=3):
    for f in maps(X, Y):
        for g in maps(Y, Z):
            gf = {x: g[f[x]] for x in X}
            assert all(image(gf, s) == image(g, image(f, s)) for s in subsets(X))
            assert all(preimage(gf, t) == preimage(f, preimage(g, t)) for t in subsets(Z))
for X in SETS:
    one = {x: x for x in X}
    assert all(image(one, s) == s == preimage(one, s) for s in subsets(X))
f = {1: "a", 2: "a", 3: "b"}
assert image(f, {1, 2}) == {"a"} and preimage(f, {"b"}) == {3}

ALT = ("A row X, arrow f, Y. Below it, P(X) with an arrow f_* to the right to P(Y), and under that P(Y) with an "
       "arrow f^* to the left back to P(X). Beside the diagram, three dots 1, 2, 3 with arrows to two dots a, b: 1 "
       "and 2 go to a, 3 goes to b.")


@figure("f6-fnt-power-set", size=(FULL, 1.5), panels=2, ratios=(1.3, 1), alt=ALT)
def power_set(a, b):
    d = Diagram(a)
    d.obj("X", (0.0, 1.0))
    d.obj("Y", (1.8, 1.0))
    d.arr("X", "Y", "f")
    d.obj("PX", (0.0, 0.0), r"\mathcal{P}(X)")
    d.obj("PY", (1.8, 0.0), r"\mathcal{P}(Y)")
    d.arr("PX", "PY", "f_*", color="accent")
    d.obj("PX2", (0.0, -0.9), r"\mathcal{P}(X)")
    d.obj("PY2", (1.8, -0.9), r"\mathcal{P}(Y)")
    d.arr("PY2", "PX2", "f^*", side="right", color="ink")
    a.caption = "direct and inverse image"
    e = Diagram(b)
    for k, y in zip((1, 2, 3), (0.8, 0.1, -0.6)):
        e.obj(str(k), (0.0, y), str(k), dot=True)
    e.obj("a", (1.4, 0.45), "a", dot=True)
    e.obj("b", (1.4, -0.6), "b", dot=True)
    for s, t in (("1", "a"), ("2", "a"), ("3", "b")):
        e.arr(s, t)
    b.caption = r"$f_*\{1, 2\} = \{a\}$, $f^*\{b\} = \{3\}$"
