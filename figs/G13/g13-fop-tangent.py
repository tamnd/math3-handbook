"""G13, Chapter 12, fig:fop-tangent. A plane W, a nearby plane, and the motion of one vector."""

from math import isclose

from mhb.figlib import FULL, figure

PHI = (0.28, 0.12)                                 # the motion sends (x, y, 0) to (x, y, 0.28 x + 0.12 y)
A, B = 2.6, 2.0


def page(x, y, z):
    return x + 0.5 * y, 0.42 * y + z


def moved(x, y):
    return x, y, PHI[0] * x + PHI[1] * y


CORNERS = [(-A, -B), (A, -B), (A, B), (-A, B)]
W1, W2 = (1.3, 0.6), (-1.2, 1.0)
total = moved(W1[0] + W2[0], W1[1] + W2[1])
assert all(isclose(s, p + q) for s, p, q in zip(total, moved(*W1), moved(*W2), strict=True))    # the motion is linear
ALT = ("A shaded plane W through the point 0, and a second plane through 0 that is a little inclined. A vector w lies in W. "
       "A short vertical arrow leads from the tip of w to the inclined plane, and it has the label epsilon v.")


@figure("g13-fop-tangent", size=(FULL * 0.9, 2.2), alt=ALT)
def tangent(c):
    c.region([page(x, y, 0) for x, y in CORNERS], color="muted", k=0.85, edge="muted", width=0.7)
    c.polygon([page(*moved(x, y)) for x, y in CORNERS], color="accent", width=1.0)
    c.segment(page(-B * PHI[1] / PHI[0], B, 0), page(B * PHI[1] / PHI[0], -B, 0), color="accent", width=0.6, dash="dashed")
    o, tip, new = page(0, 0, 0), page(*W1, 0), page(*moved(*W1))
    c.arrow(o, tip, color="ink", width=1.4)
    c.arrow(tip, new, color="accent", width=1.4)
    c.point(o, color="ink")
    c.label(o, "0", pos="left", gap=5, size="footnotesize")
    c.label(((o[0] + tip[0]) / 2, (o[1] + tip[1]) / 2), "w", pos="below", gap=4)
    c.label((tip[0], (tip[1] + new[1]) / 2), r"\varepsilon v", pos="right", gap=4, color="accent")
    c.label(page(-A, -B, 0), "W", pos="left", gap=6)
    c.label(page(*moved(A, B)), r"\widetilde{W}_\varphi", pos="right", gap=6, color="accent")
