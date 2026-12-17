"""F6, Chapter 1, fig:cat-mono-epi. The two cancellation laws.

Left: m is a monomorphism when m ∘ g = m ∘ h forces g = h, for every pair g, h into its source. Right: e is an
epimorphism when g ∘ e = h ∘ e forces g = h, for every pair g, h out of its target. The program checks both laws in
the category of finite sets: an injective map from {0, 1} to {0, 1, 2} cancels on the left among all pairs of maps
from {0, 1, 2}, a surjective map from {0, 1, 2} to {0, 1} cancels on the right, and a map that is not injective
fails to cancel.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram, compose


def functions(a, b):
    return [dict(enumerate(v)) for v in product(range(b), repeat=a)]


m = {0: 0, 1: 2}                                  # injective, {0, 1} -> {0, 1, 2}
e = {0: 0, 1: 1, 2: 1}                            # surjective, {0, 1, 2} -> {0, 1}
for g, h in product(functions(3, 2), repeat=2):
    assert compose(m, g) != compose(m, h) or g == h
for g, h in product(functions(2, 3), repeat=2):
    assert compose(g, e) != compose(h, e) or g == h
bad = {0: 0, 1: 0}                                # not injective: it does not cancel
assert any(compose(bad, g) == compose(bad, h) and g != h for g, h in product(functions(3, 2), repeat=2))

ALT = ("Two diagrams. Left: Z with two parallel arrows g and h to X, and an arrow m from X to Y. Right: X with an "
       "arrow e to Y, and two parallel arrows g and h from Y to Z.")


@figure("f6-cat-mono-epi", size=(FULL, 0.9), panels=2, alt=ALT)
def mono_epi(a, b):
    d = Diagram(a)
    d.obj("Z", (0.0, 0.0))
    d.obj("X", (1.3, 0.0))
    d.obj("Y", (2.6, 0.0))
    d.arr("Z", "X", "g", bend=0.2)
    d.arr("Z", "X", "h", bend=-0.2, side="right")
    d.arr("X", "Y", "m", color="accent")
    a.caption = "a monomorphism $m$"
    d = Diagram(b)
    d.obj("X", (0.0, 0.0))
    d.obj("Y", (1.3, 0.0))
    d.obj("Z", (2.6, 0.0))
    d.arr("X", "Y", "e", color="accent")
    d.arr("Y", "Z", "g", bend=0.2)
    d.arr("Y", "Z", "h", bend=-0.2, side="right")
    b.caption = "an epimorphism $e$"
