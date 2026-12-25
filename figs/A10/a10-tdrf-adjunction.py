"""A10, Chapter 13, fig:tdrf-adjunction. The derived adjunction of the tensor product and Hom.

The program checks the count behind the picture for finite cyclic groups with R = S = Z: the groups Hom(Z/m x Z/n, Z/p)
and Hom(Z/n, Hom(Z/m, Z/p)) have the same order.
"""

from math import gcd

from mhb.figlib import FULL, figure

# Z/m x Z/n is cyclic of order gcd(m, n), and so is Hom(Z/m, Z/n)
assert all(gcd(gcd(m, n), p) == gcd(n, gcd(m, p)) for m in range(1, 13) for n in range(1, 13) for p in range(1, 13))

ALT = ("Two shaded frames, D(R) on the left and D(S) on the right. In the left frame an arrow goes down from N to "
       "RHom_S(M, P). In the right frame an arrow goes down from the derived tensor product of M and N over R to P. "
       "At the top an arrow goes from N to the tensor product, and at the bottom an arrow goes from P to RHom_S(M, "
       "P). Both horizontal arrows carry the name of their functor, given by the bimodule M. Between the frames a "
       "dashed double arrow with the sign of an isomorphism joins the two vertical arrows.")
LEFT, RIGHT, TOP = 1.5, 9.5, 2.4


@figure("a10-tdrf-adjunction", size=(0.95 * FULL, 1.95), alt=ALT)
def adjunction(c):
    for x, name in ((LEFT, r"\mathsf{D}(R)"), (RIGHT, r"\mathsf{D}(S)")):
        c.region([(x - 1.6, -0.5), (x + 1.6, -0.5), (x + 1.6, TOP + 0.5), (x - 1.6, TOP + 0.5)], color="muted",
                 k=0.9, edge="muted", width=0.6)
        c.label((x, TOP + 0.5), name, pos="above", color="muted")
        c.arrow((x, TOP - 0.35), (x, 0.38), color="accent", width=1.2)
    c.label((LEFT, TOP), "N", pos="center")
    c.label((LEFT, 0), r"\mathbf{R}\operatorname{Hom}_S(M, P)", pos="center", box=(2.5, 0.45))
    c.label((RIGHT, TOP), r"M \otimes^{\mathbf{L}}_R N", pos="center", box=(1.6, 0.5))
    c.label((RIGHT, 0), "P", pos="center")
    c.arrow((LEFT + 1.75, TOP), (RIGHT - 1.75, TOP), width=1.0)
    c.label(((LEFT + RIGHT) / 2, TOP), r"M \otimes^{\mathbf{L}}_R -", pos="above", box=(1.6, 0.5))
    c.arrow((RIGHT - 1.75, 0), (LEFT + 1.75, 0), width=1.0)
    c.label(((LEFT + RIGHT) / 2, 0), r"\mathbf{R}\operatorname{Hom}_S(M, -)", pos="below", box=(2.5, 0.45))
    y = TOP / 2
    c.arrow((LEFT + 0.35, y), (RIGHT - 0.35, y), color="accent", width=0.9, both=True, dash="dashed")
    c.label(((LEFT + RIGHT) / 2, y), r"\cong", pos="above", color="accent")
