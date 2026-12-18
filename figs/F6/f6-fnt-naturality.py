"""F6, Chapter 2, fig:fnt-naturality. The naturality square, and one example of it.

Left: a natural transformation α: F ⇒ G has a component α_X: F(X) → G(X) at each object, and for each f: X → Y the
square G(f) ∘ α_X = α_Y ∘ F(f) commutes. Right: the singleton map η_X: X → P(X), x ↦ {x}, from the identity functor
to the covariant power set functor. The program checks this square for every map between sets with at most three
elements.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

SETS = [tuple(range(n)) for n in range(4)]
for X, Y in product(SETS, repeat=2):
    for v in product(Y, repeat=len(X)):
        f = dict(zip(X, v))
        for x in X:
            assert frozenset(f[y] for y in frozenset({x})) == frozenset({f[x]})   # f_*(η_X(x)) = η_Y(f(x))

ALT = ("Two commutative squares. Left: F(X) to F(Y) by F(f) on top, G(X) to G(Y) by G(f) below, and arrows alpha X "
       "and alpha Y down the sides. Right: X to Y by f on top, P(X) to P(Y) by f star below, and arrows eta X and eta "
       "Y down the sides.")


def square(c, tl, tr, bl, br, top, bottom, left, right):
    d = Diagram(c)
    d.obj("tl", (0.0, 1.0), tl)
    d.obj("tr", (1.8, 1.0), tr)
    d.obj("bl", (0.0, 0.0), bl)
    d.obj("br", (1.8, 0.0), br)
    d.arr("tl", "tr", top)
    d.arr("bl", "br", bottom, side="right")
    d.arr("tl", "bl", left, side="right", color="accent")
    d.arr("tr", "br", right, side="left", color="accent")


@figure("f6-fnt-naturality", size=(FULL, 1.4), panels=2, alt=ALT)
def naturality(a, b):
    square(a, "F(X)", "F(Y)", "G(X)", "G(Y)", "F(f)", "G(f)", r"\alpha_X", r"\alpha_Y")
    a.caption = r"$G(f) \circ \alpha_X = \alpha_Y \circ F(f)$"
    square(b, "X", "Y", r"\mathcal{P}(X)", r"\mathcal{P}(Y)", "f", "f_*", r"\eta_X", r"\eta_Y")
    b.caption = r"$f_*\{x\} = \{f(x)\}$"
