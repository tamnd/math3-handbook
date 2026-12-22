"""G7, Chapter 1, fig:avar-pullback. The map t -> (t^2 - 1, t^3 - t) and the pullback of the function g = x + y.

The point is t = 3/2, with the image (5/4, 15/8), and g has the value 25/8 there. The program checks the image, and that
the polynomial t^3 + t^2 - t - 1 has the same value at t.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

phi = lambda t: (t * t - 1, t ** 3 - t)
T = F(3, 2)
assert phi(T) == (F(5, 4), F(15, 8)) and sum(phi(T)) == F(25, 8) == T ** 3 + T ** 2 - T - 1

ALT = ("Three pictures from left to right: a vertical line with a point t, the nodal cubic with the point phi(t), and a "
       "vertical line, the field k, with a point g(phi(t)). An arrow phi goes from t to phi(t), and an arrow g from phi(t) "
       "to g(phi(t)). A long arrow below, labelled phi* g, goes from the first line to the last one. Under it an "
       "arrow phi* goes from right to left, from the ring k[C] under the curve to the ring k[A^1] under the first line.")

XL, XC, XR = -2.1, 0.0, 2.6
C = lambda t: (XC + 0.3 * float(phi(t)[0]), 0.16 * float(phi(t)[1]))


@figure("g7-avar-pullback", size=(FULL, 2.8), alt=ALT)
def pullback(c):
    for x, name in ((XL, r"\mathbb{A}^1"), (XR, "k")):
        c.segment((x, -0.95), (x, 0.95), color="accent", width=1.0)
        c.label((x, 0.95), name, pos="above", size="footnotesize")
    c.curve([C(-2.0 + 4.0 * i / 300) for i in range(301)], color="accent")
    c.label((XC, 0.95), "C", pos="above", size="footnotesize")
    p, q, r = (XL, 0.3), C(T), (XR, 0.3)
    c.point(p, "t", pos="left", color="ink", size="footnotesize")
    c.point(q, color="ink")
    c.label((q[0] + 0.02, q[1]), r"\varphi(t)", pos="below right", size="footnotesize")
    c.point(r, r"g(\varphi(t))", pos="right", color="ink", size="footnotesize")
    gap = 0.09
    c.arrow((p[0] + gap, p[1]), (q[0] - gap, q[1]), color="ink", width=0.7)
    c.label(((p[0] + q[0]) / 2 - 0.35, 0.3), r"\varphi", pos="above", size="footnotesize")
    c.arrow((q[0] + gap, q[1]), (r[0] - gap, r[1]), color="ink", width=0.7)
    c.label(((q[0] + r[0]) / 2, 0.3), "g", pos="above", size="footnotesize")
    c.arrow((XL, -1.2), (XR, -1.2), color="ink", width=0.7)
    c.label(((XL + XR) / 2, -1.2), r"\varphi^*g = g \circ \varphi", pos="below", size="footnotesize")
    y = -1.95
    c.label((XC, y), "k[C]", pos="center", size="footnotesize")
    c.label((XL, y), r"k[\mathbb{A}^1]", pos="center", size="footnotesize")
    c.arrow((XC - 0.35, y), (XL + 0.38, y), color="accent", width=0.9)
    c.label(((XL + XC) / 2, y), r"\varphi^*", pos="below", size="footnotesize")
