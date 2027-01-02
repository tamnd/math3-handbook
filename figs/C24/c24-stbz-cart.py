"""C24, Chapter 4, fig:stbz-cart. A cart on a rail with one inverted broom, and the four state variables.

The picture is a sketch of the model of Section 4.1: a cart at the position z on a rail, with the speed z' and the
acceleration u, and a broom of length ell on a pivot of the cart at the angle theta from the vertical. The broom
has the length 2.2 in the units of the canvas and leans to the right by 18 degrees. The program checks the length
and the angle of the drawn broom, and that the mark of z ends at the middle of the cart.
"""

import math

from mhb.figlib import figure, style

L = 2.2
TH = math.radians(18)
X0 = 0.9                        # middle of the cart, so z = X0 - O
O = -1.9                        # the mark z = 0 on the rail
P = (X0, 0.6)                   # pivot on top of the cart
Q = (P[0] + L * math.sin(TH), P[1] + L * math.cos(TH))
assert abs(math.dist(P, Q) - L) < 1e-12
assert abs(math.atan2(Q[0] - P[0], Q[1] - P[1]) - TH) < 1e-12
assert X0 - O > 2.5

ALT = ("A cart drawn as a rounded box on two wheels on a horizontal rail. A tick on the rail at the left marks the "
       "place z = 0, and an arrow below the rail from this tick to the middle of the cart is marked z. Arrows "
       "to the right of the cart are marked z' and u. A broom stands on a pivot on top of the cart and leans to the "
       "right at the angle theta from a dashed vertical line; it has the length l and ends in a dot, and a curved "
       "arrow near its top is marked theta'.")


@figure("c24-stbz-cart", size=(3.2, 2.5), aspect="equal", alt=ALT)
def cart(a):
    a.view(-2.3, 3.4, -1.05, 3.05)
    a.line((-2.2, -0.3), (3.3, -0.3), color="muted")
    a.segment((O, -0.42), (O, -0.18), color="ink", width=style.CTRL)
    a.label((O, -0.3), "0", pos="above left", gap=3)
    a.rounded_rect(X0 - 1.0, 0.0, X0 + 1.0, 0.6, 0.08, color="ink")
    a.circle((X0 - 0.6, -0.12), 0.18, color="ink")
    a.circle((X0 + 0.6, -0.12), 0.18, color="ink")
    a.arrow((O, -0.75), (X0, -0.75))
    a.label(((O + X0) / 2, -0.75), "z", pos="below", gap=3)
    a.segment((X0, -0.55), (X0, -0.9), color="muted", width=style.CONSTR)
    a.arrow((X0 + 1.15, 0.42), (X0 + 1.85, 0.42), label="z'", pos="above")
    a.arrow((X0 + 1.15, 0.12), (X0 + 1.85, 0.12), label="u", pos="below", color="accent")
    a.path([P, (P[0], P[1] + 0.8 * L)], color="muted", width=style.CONSTR, dash="dashed")
    a.segment(P, Q, color="accent")
    a.point(Q, r=2.4, color="accent")
    a.point(P, r=1.4)
    a.label(((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2), r"\ell", pos="right", gap=4, color="accent")
    a.angle(P, Q, (P[0], P[1] + 1), label=r"\theta", r=34)
    a.arc(P, L + 0.25, math.degrees(math.pi / 2 - TH) - 9, math.degrees(math.pi / 2 - TH) + 9, color="ink",
          width=style.CTRL, arrow="<-")
    a.label((P[0] + (L + 0.25) * math.sin(TH + 0.17), P[1] + (L + 0.25) * math.cos(TH + 0.17)), r"\theta'",
            pos="right", gap=3)
