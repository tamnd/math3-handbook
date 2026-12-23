"""G13, Chapter 10, fig:smo-standard. Fibres of x^2 + y^2 with the vector of the derivatives and the tangent."""

import math

from mhb.figlib import figure

POINTS = [(0.7, 200), (1.2, 105), (1.2, 325), (1.9, 35), (1.9, 235)]
ALT = ("Three circles with the centre at the origin, which are fibres of x squared plus y squared. At five points a tangent segment "
       "touches the circle, and an arrow at a right angle to it points outward. The arrow is longer on the larger circles. The "
       "origin has no arrow.")


@figure("g13-smo-standard", size=(3.5, 2.8), alt=ALT)
def standard(c):
    for r in (0.7, 1.2, 1.9):
        c.circle((0, 0), r, color="muted", width=0.8)
    for r, deg in POINTS:
        x, y = r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))
        gx, gy = 2 * x, 2 * y
        tx, ty = -y / r, x / r
        assert abs(gx * tx + gy * ty) < 1e-12 and math.hypot(gx, gy) > 1
        c.segment((x - 0.5 * tx, y - 0.5 * ty), (x + 0.5 * tx, y + 0.5 * ty), color="ink", width=1.1)
        c.arrow((x, y), (x + gx / 4, y + gy / 4), color="accent", width=1.1)
        c.point((x, y), color="ink")
    x, y = 1.9 * math.cos(math.radians(35)), 1.9 * math.sin(math.radians(35))
    c.label((1.5 * x, 1.5 * y), "(2x, 2y)", pos="right", gap=3, size="footnotesize", color="accent")
    c.point((0, 0), color="ink", hollow=True, r=2.4)
    c.label((0, 0), "0", pos="right", gap=5, size="footnotesize")
    c.label((0, -1.9), "x^2 + y^2 = c", pos="below right", gap=4, size="footnotesize")
