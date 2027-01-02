"""A11, Chapter 1, fig:agsc-tangent. The map G(k[eps]) -> G(k), with the fibre over e.

The program checks the case G = G_m over the real numbers. A point of G(R[eps]) is a + b eps with a != 0, and the map
to G(R) sends it to a. On the fibre over e = 1 the product is (1 + b eps)(1 + b' eps) = 1 + (b + b') eps, so the
product of the group is the addition of b. The program also checks that the fibre over a is a times the fibre over 1.
"""

import math

from mhb.figlib import FULL, figure


def mul(u, v):
    return (u[0] * v[0], u[0] * v[1] + u[1] * v[0])


for b in (-1.5, 0.25, 2.0):
    for b2 in (-0.5, 1.0, 3.5):
        w = mul((1.0, b), (1.0, b2))
        assert math.isclose(w[0], 1.0) and math.isclose(w[1], b + b2)
    for a in (0.5, -2.0, 3.0):
        w = mul((a, 0.0), (1.0, b))
        assert math.isclose(w[0], a) and math.isclose(w[1], a * b)

ALT = ("A horizontal line at the bottom labelled G(k), with four black dots on it; the third dot is labelled e. Above "
       "each dot stands a vertical segment, its fibre; together the segments form G(k[epsilon]). The segment above e "
       "is thick and coloured and is labelled Lie(G). An arrow on the right, labelled epsilon maps to 0, points down from the "
       "fibres to the line.")

XS = [0.4, 1.3, 2.2, 3.1]   # the dots of G(k); the third is e
E = 2
Y0, Y1, Y2 = 0.0, 0.5, 1.9  # the line of G(k), the bottom and the top of the fibres


@figure("a11-agsc-tangent", size=(FULL * 0.85, 2.0), alt=ALT)
def tangent(c):
    c.segment((0, Y0), (3.6, Y0), width=0.8)
    c.label((3.6, Y0), "G(k)", pos="right")
    for i, x in enumerate(XS):
        c.helper((x, Y0), (x, Y1))
        if i == E:
            c.segment((x, Y1), (x, Y2), color="accent", width=1.8)
        else:
            c.segment((x, Y1), (x, Y2), color="muted", width=0.8)
        c.point((x, Y0), r=2.0)
    c.label((XS[E], Y0), "e", pos="below", gap=4)
    c.label((XS[E], 1.45), r"\operatorname{Lie}(G)", pos="right", color="accent", gap=4)
    c.label((0.4, Y2), r"G(k[\varepsilon])", pos="above")
    c.arrow((4.15, 1.6), (4.15, 0.25), width=0.7)
    c.label((4.15, 0.95), r"\varepsilon \mapsto 0", pos="right", size="footnotesize")
