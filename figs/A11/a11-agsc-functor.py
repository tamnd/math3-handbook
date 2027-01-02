"""A11, Chapter 1, fig:agsc-functor. A point g of G(R) is an algebra map O(G) -> R, and G(u) sends it to u o g.

The program checks one case. G = G_m, O(G) = Q[x, 1/x], R = Q[t, 1/t], R' = Q, and u sends t to 2. The points
g = (x -> t^a) of G(R) form the group of the exponents a, and G(u) sends g to u o g, the point x -> 2^a of G(Q). The
program checks that G(u) respects the product: u(t^a t^b) = u(t^a) u(t^b).
"""

from fractions import Fraction

from mhb.figlib import FULL, figure


def u_of_power(a):
    """u(t^a) for the algebra map u: Q[t, 1/t] -> Q with u(t) = 2."""
    return Fraction(2) ** a


for a in range(-3, 4):
    for b in range(-3, 4):
        assert u_of_power(a + b) == u_of_power(a) * u_of_power(b)

ALT = ("Two diagrams side by side. On the left, O(G) has an arrow g up to R and an arrow u composed with g down to R "
       "prime, and a vertical arrow u goes from R down to R prime. On the right, the group G(R) has a vertical arrow "
       "G(u) down to the group G(R prime), and beside it g maps to u composed with g.")

TOP, BOT = 1.5, 0.0
XO, XR = 0.0, 1.9          # O(G) and the column of R, R'
XG = 3.6                   # the column of G(R), G(R')


@figure("a11-agsc-functor", size=(FULL * 0.9, 1.9), alt=ALT)
def functor(c):
    mid = (TOP + BOT) / 2
    c.label((XO, mid), r"\mathcal{O}(G)", pos="center")
    c.label((XR, TOP), "R", pos="center")
    c.label((XR, BOT), "R'", pos="center")
    c.arrow((XO + 0.35, mid + 0.1), (XR - 0.2, TOP - 0.08), width=0.8)
    c.label((0.85, 1.18), "g", pos="above left", size="footnotesize")
    c.arrow((XO + 0.35, mid - 0.1), (XR - 0.2, BOT + 0.08), width=0.8)
    c.label((0.85, 0.32), r"u \circ g", pos="below left", size="footnotesize")
    c.arrow((XR, TOP - 0.2), (XR, BOT + 0.2), width=0.8)
    c.label((XR, mid), "u", pos="right", size="footnotesize")
    c.segment((2.75, -0.15), (2.75, 1.65), color="light", width=0.4)
    c.label((XG, TOP), "G(R)", pos="center")
    c.label((XG, BOT), "G(R')", pos="center")
    c.arrow((XG, TOP - 0.2), (XG, BOT + 0.2), color="accent", width=0.9)
    c.label((XG, mid), "G(u)", pos="left", size="footnotesize", color="accent")
    c.label((XG + 0.75, TOP), "g", pos="center")
    c.label((XG + 0.75, BOT), r"u \circ g", pos="center")
    c.arrow((XG + 0.75, TOP - 0.18), (XG + 0.75, BOT + 0.2), width=0.6, dash="dashed")
