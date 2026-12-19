"""F6, Chapter 6, fig:adj-diagonal. The coproduct, the diagonal and the product: ⊔ ⊣ Δ ⊣ ×.

Left: a pair of maps X → Z and Y → Z, a morphism (X, Y) → Δ(Z) of Set × Set, is one map X ⊔ Y → Z. Right: a pair of
maps Z → X and Z → Y, a morphism Δ(Z) → (X, Y), is one map Z → X × Y. The program takes all sets X, Y, Z with at most
3 elements. It checks that the maps X ⊔ Y → Z, with X ⊔ Y = (X × {1}) ∪ (Y × {2}), correspond one to one to the pairs
of maps X → Z and Y → Z by restriction. It also checks that the maps Z → X × Y correspond to the pairs Z → X and Z → Y
by the two projections.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram


def maps(A, B):
    return [dict(zip(A, v)) for v in product(B, repeat=len(A))]


for nx, ny, nz in product(range(4), repeat=3):
    X, Y, Z = range(nx), range(ny), range(nz)
    S = [(x, 1) for x in X] + [(y, 2) for y in Y]
    restrictions = {(tuple(h[(x, 1)] for x in X), tuple(h[(y, 2)] for y in Y)) for h in maps(S, Z)}
    assert len(restrictions) == len(maps(S, Z)) == nz ** nx * nz ** ny
    P = [(x, y) for x in X for y in Y]
    projections = {(tuple(h[z][0] for z in Z), tuple(h[z][1] for z in Z)) for h in maps(Z, P)}
    assert len(projections) == len(maps(Z, P)) == nx ** nz * ny ** nz

ALT = ("Two panels. Left: X and Y at the top with injections into X disjoint union Y in the middle, and maps f and g "
       "down to Z; a dashed map from the disjoint union to Z. Right: Z at the top with maps f and g to X and Y at the "
       "bottom, and a dashed map from Z to X times Y in the middle, with the projections.")


@figure("f6-adj-diagonal", size=(FULL, 1.9), panels=2, alt=ALT)
def diagonal(a, b):
    d = Diagram(a)
    d.obj("X", (0.0, 1.6))
    d.obj("Y", (2.4, 1.6))
    d.obj("S", (1.2, 1.6), r"X \sqcup Y")
    d.obj("Z", (1.2, 0.0))
    d.arr("X", "S", "")
    d.arr("Y", "S", "")
    d.arr("X", "Z", "f", side="right")
    d.arr("Y", "Z", "g")
    d.arr("S", "Z", "[f, g]", dash="dashed", color="accent", side="right")
    a.caption = r"$(X, Y) \to \Delta(Z)$ is $X \sqcup Y \to Z$"
    e = Diagram(b)
    e.obj("Z", (1.2, 1.6))
    e.obj("X", (0.0, 0.0))
    e.obj("Y", (2.4, 0.0))
    e.obj("P", (1.2, 0.0), r"X \times Y")
    e.arr("P", "X", "")
    e.arr("P", "Y", "")
    e.arr("Z", "X", "f", side="right")
    e.arr("Z", "Y", "g")
    e.arr("Z", "P", r"\langle f, g \rangle", dash="dashed", color="accent", side="right")
    b.caption = r"$\Delta(Z) \to (X, Y)$ is $Z \to X \times Y$"
