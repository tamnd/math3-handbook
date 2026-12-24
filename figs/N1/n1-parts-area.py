"""N1, Chapter 11, fig:ftc-parts-area. Integration by parts as two areas that fill a rectangle.

A curve in the (u, v)-plane from (u(a), v(a)) to (u(b), v(b)), here v = 0.4 + 0.5 u^2 for u from 0.6 to 2. The area
under the curve is the integral of v du, and the area to its left is the integral of u dv. Together with the small
rectangle u(a) v(a) they fill the rectangle u(b) v(b), so the two integrals add up to u(b) v(b) - u(a) v(a). Here the
integrals are 1393/750 and 1946/750, about 1.8573 and 2.5947, and u(b) v(b) - u(a) v(a) = 4.8 - 0.348 = 4.452. The
program checks this with fractions.
"""

from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure, style

U0, U1 = 0.6, 2.0


def v(u):
    return 0.4 + 0.5 * u * u


u0, u1 = Fr(3, 5), Fr(2)
V = lambda u: Fr(2, 5) + u * u / 2  # noqa: E731
VDU = Fr(2, 5) * (u1 - u0) + (u1 ** 3 - u0 ** 3) / 6   # the integral of v du
UDV = (u1 ** 3 - u0 ** 3) / 3                           # the integral of u dv, with dv = u du
assert VDU == Fr(1393, 750) and UDV == Fr(1946, 750)
assert VDU + UDV == u1 * V(u1) - u0 * V(u0) == Fr(4452, 1000)


@figure("n1-parts-area", size=(WIDE, 2.4), aspect="auto", alt="A rising curve in the u v plane. The region below it, down to the u axis, is shaded dark and labelled as the integral of v du, and the region to its left, out to the v axis, is shaded light and labelled as the integral of u dv. With a small corner rectangle they fill one large rectangle.")
def parts(c):
    V0, V1 = v(U0), v(U1)
    c.axes(0, 2.4, 0, 2.8, xlabel="u", ylabel="v", xticks=[U0, U1], xticklabels=[r"$u(a)$", r"$u(b)$"], yticks=[V0, V1], yticklabels=[r"$v(a)$", r"$v(b)$"])
    us = [U0 + (U1 - U0) * i / 80 for i in range(81)]
    c.region([(U0, 0)] + [(u, v(u)) for u in us] + [(U1, 0)], k=0.65)
    c.region([(0, V0)] + [(u, v(u)) for u in us] + [(0, V1)], color="grey", k=0.7)
    c.region([(0, 0), (U0, 0), (U0, V0), (0, V0)], color="grey", k=0.9, edge="ink", width=style.CONSTR)
    c.polygon([(0, 0), (U1, 0), (U1, V1), (0, V1)], color="ink", width=style.CTRL, dash="dashed")
    c.curve([(u, v(u)) for u in us], width=style.CURVE)
    c.label((1.45, 0.45), r"\int v \, du", pos="center", size="footnotesize")
    c.label((0.55, 1.75), r"\int u \, dv", pos="center", size="footnotesize")
