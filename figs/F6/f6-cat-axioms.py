"""F6, Chapter 1, fig:cat-axioms. The axioms of a category as diagrams.

Left: four objects W, X, Y and Z in a row with the morphisms f, g and h. The two bent arrows are the composites
g ∘ f and h ∘ g, and the long arrow below is h ∘ (g ∘ f) = (h ∘ g) ∘ f, the same morphism by associativity. Right:
the two identity triangles, 1_Y ∘ f = f and f ∘ 1_X = f. The program checks both axioms in the category of finite
sets: for every triple of functions between sets with two or three elements it composes them both ways.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram, compose


def functions(a, b):
    """All functions from range(a) to range(b), as dicts."""
    return [dict(enumerate(v)) for v in product(range(b), repeat=a)]


ident = lambda n: {i: i for i in range(n)}
for f, g, h in product(functions(2, 3), functions(3, 2), functions(2, 3)):
    assert compose(h, compose(g, f)) == compose(compose(h, g), f)
for f in functions(2, 3):
    assert compose(ident(3), f) == f and compose(f, ident(2)) == f

ALT = ("Two diagrams. Left: objects W, X, Y and Z in a row with arrows f, g and h between neighbours. A bent arrow "
       "above goes from W to Y and is labelled g after f, another goes from X to Z and is labelled h after g, and a "
       "long arrow below goes from W to Z with the label h after g after f. Right: a triangle with X, X and Y, where "
       "the identity of X followed by f equals f, and a triangle with X, Y and Y, where f followed by the identity "
       "of Y equals f.")


@figure("f6-cat-axioms", size=(FULL, 1.55), panels=2, ratios=(1.6, 1), alt=ALT)
def axioms(a, b):
    d = Diagram(a)
    for k, x in zip("WXYZ", (0.0, 1.5, 3.0, 4.5)):
        d.obj(k, (x, 0.0))
    d.arr("W", "X", "f")
    d.arr("X", "Y", "g")
    d.arr("Y", "Z", "h")
    d.arr("W", "Y", r"g \circ f", bend=0.28, color="accent")
    d.arr("X", "Z", r"h \circ g", bend=0.28, color="accent", side="left")
    d.arr("W", "Z", r"h \circ g \circ f", bend=-0.16, side="right", dash="dashed")
    a.caption = "associativity"
    e = Diagram(b)
    e.obj("X1", (0.0, 0.0), "X")
    e.obj("X2", (1.2, 0.0), "X")
    e.obj("Y1", (1.2, -1.1), "Y")
    e.obj("Y2", (2.4, -1.1), "Y")
    e.arr("X1", "X2", "1_X")
    e.arr("X2", "Y1", "f", side="left")
    e.arr("X1", "Y1", "f", side="right", color="accent")
    e.arr("Y1", "Y2", "1_Y", side="right")
    e.arr("X2", "Y2", "f", side="left", color="accent")
    b.caption = "the identities"
