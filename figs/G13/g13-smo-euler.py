"""G13, Chapter 10, fig:smo-euler. The plane without the origin over the projective line, with the vector (x_0, x_1)."""

import math

from mhb.figlib import figure

SLOPES = [-0.5, -0.25, 0.0, 0.25, 0.5]
AT = 2.9                                             # the vertical line x_0 = AT is a picture of the chart with t = x_1/x_0
STARTS = [(1.1, -0.55), (-0.9, 0.225), (1.2, 0.0), (-1.2, -0.3), (0.9, 0.45)]
for (x, y), m in zip(STARTS, SLOPES, strict=True):
    assert math.isclose(y, m * x)
    assert abs((-y / x ** 2) * x + (1 / x) * y) < 1e-12      # the differential of x_1/x_0 is 0 on the vector (x_0, x_1)
ALT = ("The plane with five lines through the origin, and the origin is left out. On each line one point carries an arrow along the "
       "line, away from the origin: it is the vector with the coordinates of the point. At the right each line meets a vertical "
       "line, which is a picture of the projective line, in one point.")


@figure("g13-smo-euler", size=(4.25, 2.5), alt=ALT)
def euler(c):
    for m in SLOPES:
        c.segment((-2.7, -2.7 * m), (AT, AT * m), color="muted", width=0.6)
        c.point((AT, AT * m), color="ink")
    c.segment((AT, -1.8), (AT, 1.8), color="ink", width=1.2)
    c.label((AT, 1.8), r"\mathbb{P}^1", pos="above", gap=3)
    c.label((AT, AT * 0.25), "x_1/x_0", pos="right", gap=6, size="footnotesize")
    for x, y in STARTS:
        c.arrow((x, y), (2 * x, 2 * y), color="accent", width=1.3)
        c.point((x, y), color="accent")
    c.point((0, 0), color="ink", hollow=True, r=2.4)
    c.label((0, -0.12), "0", pos="below", gap=5, size="footnotesize")
    c.label((0.9, 0.45), "(x_0, x_1)", pos="above left", gap=4, size="footnotesize", color="accent")
    c.label((-1.2, 1.55), r"\mathbb{A}^2 \setminus 0", pos="center")
