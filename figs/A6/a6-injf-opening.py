"""A6, Chapter 7, fig:injf-opening. Extending a map into a module along an injective map.

(a) The general triangle: i: A -> B injective, f: A -> E, and the extension g: B -> E with gi = f, dashed, in the
accent colour. (b) The inclusion 2Z -> Z and the map f with f(2) = 1. Below, into Q, the extension g(1) = 1/2 exists.
Above, into Z, it does not: an extension would need an integer g(1) with 2 g(1) = 1. The program checks both claims:
g(x) = x/2 agrees with f on 2Z, and no integer y in a range has 2y = 1.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

assert all(Fr(2 * k, 2) == k for k in range(-20, 21))        # g(2k) = k = f(2k), so g extends f
assert not [y for y in range(-100, 101) if 2 * y == 1]        # no integer g(1) works

ALT = ("Two panels. Left: A maps to B by the injective map i, A maps down to E by f, and a dashed arrow g in the "
       "accent colour goes from B to E. Right: 2Z maps to Z by inclusion. Below, f sends 2Z to Q, and the dashed "
       "arrow g from Z to Q has g of 1 equal to one half. Above, f sends 2Z to Z, and a dashed grey arrow from Z "
       "to Z is marked no g, since 2 g of 1 would be 1.")


@figure("a6-injf-opening", size=(FULL, 2.2), panels=2, alt=ALT)
def opening(a, b):
    a.label((0.0, 1.4), "A", pos="center")
    a.label((2.2, 1.4), "B", pos="center")
    a.label((0.0, 0.0), "E", pos="center")
    a.arrow((0.25, 1.4), (1.95, 1.4), width=0.7, label="i", pos="above", at=0.5)
    a.arrow((0.0, 1.15), (0.0, 0.25), width=0.7, label="f", pos="left", at=0.5)
    a.arrow((2.0, 1.2), (0.25, 0.15), width=0.9, color="accent", dash="dashed", label="g", pos="below right",
            at=0.5)
    a.label((1.1, -0.6), "gi = f", pos="center", size="footnotesize", color="muted")

    b.label((0.0, 1.4), r"2\mathbb{Z}", pos="center")
    b.label((2.2, 1.4), r"\mathbb{Z}", pos="center")
    b.arrow((0.35, 1.4), (1.95, 1.4), width=0.7, label=r"\subset", pos="above", at=0.5)
    b.label((0.0, 0.0), r"\mathbb{Q}", pos="center")
    b.arrow((0.0, 1.15), (0.0, 0.25), width=0.7, label="f(2) = 1", pos="left", at=0.5)
    b.arrow((2.0, 1.2), (0.25, 0.15), width=0.9, color="accent", dash="dashed",
            label=r"g(1) = \tfrac12", pos="below right", at=0.5)
    b.label((0.0, 2.8), r"\mathbb{Z}", pos="center")
    b.arrow((0.0, 1.65), (0.0, 2.55), width=0.7, label="f(2) = 1", pos="left", at=0.5)
    b.arrow((2.0, 1.6), (0.25, 2.65), width=0.7, color="muted", dash="dashed")
    b.label((1.25, 2.35), r"\text{no } g", pos="above right", size="footnotesize", color="muted")
