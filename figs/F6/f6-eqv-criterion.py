"""F6, Chapter 3, fig:eqv-criterion. How the criterion builds the inverse functor.

For g: Y → Y', the top arrow ε_{Y'}^{-1} ∘ g ∘ ε_Y goes from F(G(Y)) to F(G(Y')), and G(g) is the one h with
F(h) equal to it. The program takes the groupoid of the sets {1, 2}, {1, 3} and {2, 3} with all bijections, and
the inclusion F of B S_2 as the full subcategory on {1, 2}. It chooses G(Y) = * and ε_Y: {1, 2} → Y, the bijection
that keeps the order. For every g it checks that exactly one permutation h of {1, 2} has F(h) equal to the top
arrow, and then checks that G keeps identities and composites and that ε is natural.
"""

from itertools import permutations, product

from mhb.figlib import FULL, figure

from _f6 import Diagram, compose

SETS = [(1, 2), (1, 3), (2, 3)]
S2 = [{1: 1, 2: 2}, {1: 2, 2: 1}]      # the morphisms of B S_2; F sends each to the same map of {1, 2}


def bijections(X, Y):
    return [dict(zip(X, p)) for p in permutations(Y)]


def inverse(f):
    return {v: k for k, v in f.items()}


def eps(Y):
    return dict(zip((1, 2), sorted(Y)))


def G(g, Y, Y2):
    top = compose(inverse(eps(Y2)), compose(g, eps(Y)))
    hits = [h for h in S2 if h == top]
    assert len(hits) == 1
    return hits[0]


morphisms = [(Y, Y2, g) for Y, Y2 in product(SETS, repeat=2) for g in bijections(Y, Y2)]
for Y in SETS:
    assert G({y: y for y in Y}, Y, Y) == S2[0]
for (X, Y, f), (Y2, Z, g) in product(morphisms, repeat=2):
    if Y == Y2:
        assert G(compose(g, f), X, Z) == compose(G(g, Y, Z), G(f, X, Y))
for Y, Y2, g in morphisms:
    assert compose(eps(Y2), G(g, Y, Y2)) == compose(g, eps(Y))

ALT = ("A square. Top: F of G of Y to F of G of Y prime, a dashed arrow F of h. Bottom: Y to Y prime, the arrow g. "
       "Down the sides, the isomorphisms epsilon Y and epsilon Y prime in the accent colour.")


@figure("f6-eqv-criterion", size=(FULL, 1.4), alt=ALT)
def criterion(c):
    d = Diagram(c)
    d.obj("FGY", (0.0, 1.0), "F(G(Y))")
    d.obj("FGY2", (2.6, 1.0), "F(G(Y'))")
    d.obj("Y", (0.0, 0.0), "Y")
    d.obj("Y2", (2.6, 0.0), "Y'")
    d.arr("FGY", "FGY2", "F(h)", dash="dashed")
    d.arr("Y", "Y2", "g", side="right")
    d.arr("FGY", "Y", r"\varepsilon_Y", side="right", color="accent")
    d.arr("FGY2", "Y2", r"\varepsilon_{Y'}", side="left", color="accent")
