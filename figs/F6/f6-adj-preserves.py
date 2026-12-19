"""F6, Chapter 6, fig:adj-preserves. The proof that a right adjoint preserves limits, as a chain of bijections.

Let F ⊣ G, and let D be a diagram in the codomain of F with a limit. The morphisms X → G(lim D) correspond to the
morphisms F(X) → lim D by the adjunction, and these correspond to the cones from F(X) over D by the limit. By the
adjunction at each leg, these correspond to the cones from X over G ∘ D. So G(lim D), with the legs G(p_i), is a limit
of G ∘ D. The program takes the adjunction - × Y ⊣ (-)^Y on finite sets with Y = {0, 1}, and the parallel pair f(b) =
b mod 3 and g(b) = 2b mod 3 from B = {0, ..., 5} to C = {0, 1, 2}. For each set X with at most 2 elements it builds
the four sets of the chain and checks that they have the same size. For each h: X → E^Y, with E the equalizer, it also
checks that the leg x ↦ (y ↦ h(x)(y)) into B^Y is a cone from X over G ∘ D.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

Y = (0, 1)
B, C = range(6), range(3)
f = {b: b % 3 for b in B}
g = {b: (2 * b) % 3 for b in B}
E = [b for b in B if f[b] == g[b]]
assert E == [0, 3]
EY = list(product(E, repeat=len(Y)))            # G(lim D) = E^Y
BY = list(product(B, repeat=len(Y)))


def maps(S, T):
    return [dict(zip(S, v)) for v in product(T, repeat=len(S))]


for n in range(3):
    X = range(n)
    XY = [(x, y) for x in X for y in Y]
    hom_GL = maps(X, EY)                                                     # X → G(lim D)
    hom_FL = maps(XY, E)                                                     # F(X) → lim D
    cones_F = [k for k in maps(XY, B) if all(f[k[p]] == g[k[p]] for p in XY)]          # cones F(X) over D
    cones_G = [k for k in maps(X, BY) if all(f[k[x][y]] == g[k[x][y]] for x in X for y in Y)]   # cones X over G D
    assert len(hom_GL) == len(hom_FL) == len(cones_F) == len(cones_G) == len(E) ** (2 * n)
    for h in hom_GL:
        k = {x: tuple(h[x][y] for y in Y) for x in X}                        # the composite of the chain
        assert k in cones_G

ALT = ("Four boxes in a row, joined by three arrows marked with isomorphism signs. The boxes hold the morphisms from X "
       "to G(lim D), the morphisms from F(X) to lim D, the cones from F(X) over D, and the cones from X over G D. The "
       "arrows are labelled adjunction, limit and adjunction.")


@figure("f6-adj-preserves", size=(FULL, 0.9), alt=ALT)
def preserves(c):
    d = Diagram(c, size="footnotesize", label_size="scriptsize")
    d.obj("a", (0.0, 0.0), r"\mathcal{C}(X, G(\lim D))")
    d.obj("b", (2.75, 0.0), r"\mathcal{D}(F(X), \lim D)")
    d.obj("c", (5.5, 0.0), r"\mathrm{Cone}(F(X), D)")
    d.obj("d", (8.1, 0.0), r"\mathrm{Cone}(X, G \circ D)")
    d.arr("a", "b", r"\cong")
    d.arr("b", "c", r"\cong")
    d.arr("c", "d", r"\cong")
    c.text((1.38, -0.35), "adjunction", pos="center", size="scriptsize", color="muted")
    c.text((4.13, -0.35), "limit", pos="center", size="scriptsize", color="muted")
    c.text((6.8, -0.35), "adjunction", pos="center", size="scriptsize", color="muted")
