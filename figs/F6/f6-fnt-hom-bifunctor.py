"""F6, Chapter 2, fig:fnt-hom-bifunctor. Hom(f, g) composes before and after.

For f: X' → X and g: Y → Y', the map Hom(f, g): Hom(X, Y) → Hom(X', Y') sends h to g ∘ h ∘ f. It is contravariant in
the first place and covariant in the second. The program checks the two laws of a functor from Set^op × Set to Set,
Hom(f ∘ f', g' ∘ g) = Hom(f', g') ∘ Hom(f, g) and Hom(1, 1) = 1, for all maps between sets with at most two elements.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram, compose

SETS = [tuple(range(n)) for n in range(3)]


def maps(xs, ys):
    return [dict(zip(xs, v)) for v in product(ys, repeat=len(xs))]


def hom(f, g):
    return lambda h: compose(g, compose(h, f))


checked = 0
for X2, X1, X, Y, Y1, Y2 in product(SETS, repeat=6):
    for f, f1, g, g1 in product(maps(X1, X), maps(X2, X1), maps(Y, Y1), maps(Y1, Y2)):
        for h in maps(X, Y):
            assert hom(compose(f, f1), compose(g1, g))(h) == hom(f1, g1)(hom(f, g)(h))
            checked += 1
for X, Y in product(SETS, repeat=2):
    one_x, one_y = {x: x for x in X}, {y: y for y in Y}
    assert all(hom(one_x, one_y)(h) == h for h in maps(X, Y))
assert checked > 100

ALT = ("A row of four objects X prime, X, Y, Y prime, with arrows f from X prime to X, h from X to Y and g from Y to "
       "Y prime. A bent arrow from X prime to Y prime below them is labelled g h f.")


@figure("f6-fnt-hom-bifunctor", size=(FULL, 1.2), alt=ALT)
def hom_bifunctor(c):
    d = Diagram(c)
    for k, (key, tex) in enumerate((("X1", "X'"), ("X", "X"), ("Y", "Y"), ("Y1", "Y'"))):
        d.obj(key, (1.5 * k, 0.0), tex)
    d.arr("X1", "X", "f", color="accent")
    d.arr("X", "Y", "h")
    d.arr("Y", "Y1", "g", color="accent")
    d.arr("X1", "Y1", r"\mathrm{Hom}(f, g)(h) = g \circ h \circ f", bend=-0.22, side="right")
