"""F6, Chapter 12, fig:shv-images. Direct and inverse image along a continuous map.

(a) A continuous map f : X → Y gives the direct image f_∗ : Sh(X) → Sh(Y) and the inverse image f^{-1} : Sh(Y) →
Sh(X), with f^{-1} ⊣ f_∗. (b) For the map f from the discrete space {p, q} to a point, a sheaf F on {p, q} is a pair
of sets, and f_∗ F = F(p) × F(q). For |A| = 2, |F(p)| = 2 and |F(q)| = 3, the program counts 2^2 · 3^2 = 36
morphisms f^{-1} A → F and 6^2 = 36 maps A → f_∗ F, and checks that the bijection of the adjunction matches them.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

SA, SP, SQ = 2, 2, 3                                             # |A|, |F(p)|, |F(q)|


def maps(m, n):
    return list(product(range(n), repeat=m))


# A sheaf on the discrete space {p, q} is its pair of stalks, and F({p, q}) = F(p) × F(q) by gluing.
pushed = [(i, j) for i in range(SP) for j in range(SQ)]          # f_∗ F at the point
assert len(pushed) == 6
# f^{-1} A is the constant sheaf: A at p and at q, so a morphism f^{-1} A → F is a pair of maps A → F(p), A → F(q).
left = [(gp, gq) for gp in maps(SA, SP) for gq in maps(SA, SQ)]
right = maps(SA, len(pushed))                                     # the maps A → f_∗ F
assert len(left) == SP ** SA * SQ ** SA == 36 and len(right) == 6 ** SA == 36
phi = {(gp, gq): tuple(pushed.index((gp[x], gq[x])) for x in range(SA)) for gp, gq in left}
assert sorted(phi.values()) == sorted(right)                       # the adjunction bijection

ALT = ("Left: the categories Sh of Y and Sh of X, side by side, with an arrow f inverse from Sh of Y to Sh of X and "
       "an arrow f lower star back, and the adjunction symbol between them. Right: two columns of dots over the "
       "points p and q, with 2 and 3 dots, an arrow f to a single point, and above that point a grid of 2 by 3 "
       "dots for f lower star F.")


@figure("f6-shv-images", size=(FULL, 1.9), panels=2, alt=ALT)
def images(a, b):
    d = Diagram(a)
    d.obj("Y", (0.0, 0.0), r"\mathsf{Sh}(Y)")
    d.obj("X", (2.4, 0.0), r"\mathsf{Sh}(X)")
    d.arr("Y", "X", r"f^{-1}", shift=0.18)
    d.arr("X", "Y", r"f_\ast", shift=0.18)
    a.label((1.2, 0.0), r"\perp", pos="center", size="small")
    a.caption = r"$f^{-1} \dashv f_\ast$"
    for k, n in enumerate([SP, SQ]):
        b.point((0.6 * k, -0.5), color="ink")
        b.label((0.6 * k, -0.5), "pq"[k], pos="below", size="small")
        for i in range(n):
            b.point((0.6 * k, -0.1 + 0.3 * i), color="series1")
    b.segment((-0.3, -0.5), (0.9, -0.5), color="muted", dash="dashed")
    b.arrow((1.2, -0.5), (2.1, -0.5), label="f", pos="above")
    b.point((2.7, -0.5), color="ink")
    b.label((2.7, -0.5), r"\ast", pos="below", size="small")
    for i, j in pushed:
        b.point((2.4 + 0.3 * j, -0.1 + 0.3 * i), color="series2")
    b.caption = r"$f_\ast F = F(p) \times F(q)$"
