"""F6, Chapter 3, fig:eqv-equivalence. The sets with two elements and the group S_2.

The one object * of B S_2 has the swap s as its other morphism. The groupoid of the sets with two elements is shown
on three of them, {1, 2}, {1, 3} and {2, 3}. The functor F sends * to [2] = {1, 2}. The numbering φ_X sends the
smaller element of X to 1 and the larger to 2, and G(f) = φ_Y ∘ f ∘ φ_X^{-1}. The program builds the 18 bijections
between the three sets, checks that G keeps identities and composites, and checks that the components
ε_X = φ_X^{-1} make every naturality square commute: ε_Y ∘ F(G(f)) = f ∘ ε_X.
"""

from itertools import permutations, product

from mhb.figlib import FULL, figure

from _f6 import Diagram, compose

SETS = [(1, 2), (1, 3), (2, 3)]


def bijections(X, Y):
    return [dict(zip(X, p)) for p in permutations(Y)]


def phi(X):
    """The numbering of X: its smaller element to 1, its larger to 2."""
    return {x: i + 1 for i, x in enumerate(sorted(X))}


def inverse(f):
    return {v: k for k, v in f.items()}


def G(f, X, Y):
    return compose(phi(Y), compose(f, inverse(phi(X))))


morphisms = [(X, Y, f) for X, Y in product(SETS, repeat=2) for f in bijections(X, Y)]
assert len(morphisms) == 18
for X in SETS:
    assert G({x: x for x in X}, X, X) == {1: 1, 2: 2}
for (X, Y, f), (Y2, Z, g) in product(morphisms, repeat=2):
    if Y == Y2:
        assert G(compose(g, f), X, Z) == compose(G(g, Y, Z), G(f, X, Y))
for X, Y, f in morphisms:
    eps_X, eps_Y = inverse(phi(X)), inverse(phi(Y))
    assert compose(eps_Y, G(f, X, Y)) == compose(f, eps_X)

ALT = ("On the left, one object star with a loop s. On the right, a triangle of the sets 1 2, 1 3 and 2 3 with "
       "arrows between them. A dashed arrow F goes from the star to the set 1 2, which has a loop F of s, and grey arrows epsilon go from "
       "the set 1 2 to the other two sets.")


@figure("f6-eqv-equivalence", size=(FULL, 1.8), alt=ALT)
def equivalence(c):
    d = Diagram(c)
    d.obj("*", (0.0, 1.0), r"\ast")
    d.loop("*", "s", angle=90)
    d.obj("12", (2.2, 1.0), r"\{1, 2\}")
    d.obj("13", (4.2, 2.0), r"\{1, 3\}")
    d.obj("23", (4.2, 0.0), r"\{2, 3\}")
    d.arr("*", "12", "F", dash="dashed")
    d.loop("12", "F(s)", angle=270)
    d.arr("12", "13", r"\varepsilon_{\{1, 3\}}", color="muted")
    d.arr("12", "23", r"\varepsilon_{\{2, 3\}}", side="right", color="muted")
    d.arr("13", "23", "", bend=0.15)
    d.arr("23", "13", "", bend=0.15)
