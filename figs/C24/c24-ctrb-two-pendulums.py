"""C24, Chapter 2, fig:ctrb-two-pendulums. A cart with two inverted pendulums of different lengths.

The picture is a sketch of the model of Section 2.1: a cart that moves on a line with the acceleration u, and two
rods on pivots of the cart at the angles theta_1 and theta_2 from the vertical. The rods have the lengths 2.4 and
1.4 in the units of the canvas, and they lean to the right by 14 and 22 degrees. The program checks the lengths and
the angles of the drawn rods.
"""

import math

from mhb.figlib import figure, style

L1, L2 = 2.4, 1.4
TH1, TH2 = math.radians(14), math.radians(22)
P1, P2 = (-0.7, 0.6), (0.8, 0.6)


def tip(p, length, th):
    return (p[0] + length * math.sin(th), p[1] + length * math.cos(th))


Q1, Q2 = tip(P1, L1, TH1), tip(P2, L2, TH2)
assert abs(math.dist(P1, Q1) - L1) < 1e-12 and abs(math.dist(P2, Q2) - L2) < 1e-12
assert abs(math.atan2(Q1[0] - P1[0], Q1[1] - P1[1]) - TH1) < 1e-12
assert abs(math.atan2(Q2[0] - P2[0], Q2[1] - P2[1]) - TH2) < 1e-12
assert Q1[1] > Q2[1] + 0.8

ALT = ("A cart drawn as a rounded box on two wheels on a horizontal ground line. An arrow to the right of the "
       "cart is marked u. Two rods stand on pivots on top of the cart and lean to the right: a long rod of length "
       "l_1 at the angle theta_1 from a dashed vertical line, and a short rod of length l_2 at the angle theta_2. "
       "Each rod ends in a dot.")


@figure("c24-ctrb-two-pendulums", size=(3.0, 2.6), aspect="equal", alt=ALT)
def two_pendulums(a):
    a.view(-2.1, 3.0, -0.45, 3.1)
    a.line((-2.0, -0.3), (2.9, -0.3), color="muted")
    a.rounded_rect(-1.6, 0.0, 1.6, 0.6, 0.08, color="ink")
    a.circle((-1.0, -0.12), 0.18, color="ink")
    a.circle((1.0, -0.12), 0.18, color="ink")
    a.arrow((1.75, 0.3), (2.6, 0.3), label="u", pos="above")
    for p, q, length, name, th, r in ((P1, Q1, L1, r"\ell_1", r"\theta_1", 48), (P2, Q2, L2, r"\ell_2", r"\theta_2", 28)):
        a.path([p, (p[0], p[1] + 0.75 * length)], color="muted", width=style.CONSTR, dash="dashed")
        a.segment(p, q, color="accent")
        a.point(q, r=2.4, color="accent")
        a.point(p, r=1.4)
        a.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), name, pos="right", gap=4, color="accent")
        a.angle(p, q, (p[0], p[1] + 1), label=th, r=r)
