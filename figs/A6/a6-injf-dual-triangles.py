"""A6, Chapter 7, fig:injf-dual-triangles. Projective, injective and flat modules side by side.

(a) P projective: a map f: P -> C lifts along a surjective map B -> C to g: P -> B. (b) E injective: a map f: A -> E
extends along an injective map A -> B to g: B -> E. (c) N flat: an injective map A -> B stays injective after
- (x) N. The new arrows are dashed, in the accent colour. The program checks one case of each over Z: Z lifts along
Z -> Z/2, Q extends along 2Z -> Z, and Q keeps the injection x -> 2x of Z injective.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

assert (lambda g1: g1 % 2 == 1)(1)                               # lift of 1 in Z/2 along Z -> Z/2
assert all(Fr(2 * k) / 2 == k for k in range(-9, 10))            # g(x) = x/2 extends f(2k) = k into Q
assert len({2 * Fr(a, b) for a in range(-6, 7) for b in range(1, 5)}) == \
    len({Fr(a, b) for a in range(-6, 7) for b in range(1, 5)})   # x -> 2x injective on Q

ALT = ("Three panels. Left: P above, B and C in a row below with an arrow from B onto C, an arrow f from P down to "
       "C, and a dashed arrow g in the accent colour from P to B. Middle: A and B in a row above with an injective "
       "arrow, an arrow f from A down to E, and a dashed arrow g from B to E. Right: A to B injective above, and "
       "below A tensor N to B tensor N, with the lower arrow dashed in the accent colour and marked injective.")


@figure("a6-injf-dual-triangles", size=(FULL, 1.9), panels=3, alt=ALT)
def triangles(a, b, c):
    a.label((2.0, 1.4), "P", pos="center")
    a.label((0.0, 0.0), "B", pos="center")
    a.label((2.0, 0.0), "C", pos="center")
    a.arrow((0.25, 0.0), (1.75, 0.0), width=0.7, label=r"\text{onto}", pos="below", at=0.5)
    a.arrow((2.0, 1.15), (2.0, 0.25), width=0.7, label="f", pos="right", at=0.5)
    a.arrow((1.8, 1.25), (0.2, 0.2), width=0.9, color="accent", dash="dashed", label="g", pos="above left", at=0.5)

    b.label((0.0, 1.4), "A", pos="center")
    b.label((2.0, 1.4), "B", pos="center")
    b.label((0.0, 0.0), "E", pos="center")
    b.arrow((0.25, 1.4), (1.75, 1.4), width=0.7, label="1 \\text{-} 1", pos="above", at=0.5)
    b.arrow((0.0, 1.15), (0.0, 0.25), width=0.7, label="f", pos="left", at=0.5)
    b.arrow((1.8, 1.2), (0.2, 0.15), width=0.9, color="accent", dash="dashed", label="g", pos="below right", at=0.5)

    c.label((0.0, 1.4), "A", pos="center")
    c.label((2.0, 1.4), "B", pos="center")
    c.arrow((0.25, 1.4), (1.75, 1.4), width=0.7, label="1 \\text{-} 1", pos="above", at=0.5)
    c.label((0.0, 0.0), r"A \otimes N", pos="center")
    c.label((2.0, 0.0), r"B \otimes N", pos="center")
    c.arrow((0.5, 0.0), (1.5, 0.0), width=0.9, color="accent", dash="dashed", label="1 \\text{-} 1", pos="below",
            at=0.5)
    c.helper((0.0, 1.15), (0.0, 0.25))
    c.helper((2.0, 1.15), (2.0, 0.25))
