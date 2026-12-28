"""G14, Chapter 13, fig:chrn-deformation. The curves v = t u^2 and v^2 = u^2 (1 + t u) for t = 1, 1/2, 1/4 and 0."""

from fractions import Fraction as Q
from math import sqrt

from mhb.figlib import FULL, figure

TIMES = [(Q(1), "1"), (Q(1, 2), r"\tfrac{1}{2}"), (Q(1, 4), r"\tfrac{1}{4}"), (Q(0), "0")]
R = Q(13, 10)

# with x = t u and y = t v the curves are y = x^2 and y^2 = x^2 (x + 1)
for t, _ in TIMES[:3]:
    for u in (Q(-1, 2), Q(1, 3), Q(5, 4)):
        x, y = t * u, t * (t * u * u)
        assert y == x * x
        assert t * t * (u * u * (1 + t * u)) == x * x * (x + 1)

ALT = ("Two rows of four small pictures, for the values 1, one half, one quarter and 0 of lambda. Top row: a parabola becomes "
       "flatter and ends as a horizontal line. Bottom row: a curve with a node and a loop opens and ends as two crossing lines.")


@figure("g14-chrn-deformation", size=(FULL, 2.5), alt=ALT)
def deformation(c):
    n = 60
    for k, (t, name) in enumerate(TIMES):
        x0, col, t = 4.2 * k, "series2" if k == 3 else "series1", float(t)
        us = [float(R) * (2 * j / n - 1) for j in range(n + 1)]
        c.curve([(x0 + u, 2.8 + t * u * u) for u in us], color=col, width=1.4)
        c.point((x0, 2.8), r=2.0)
        a = max(-1.0 / t if t else -9.0, -float(R))
        # if the loop is complete, u = a + (R - a) s^2 keeps it smooth at its end
        ws = [a + (float(R) - a) * (j / n) ** (2 if a > -float(R) else 1) for j in range(n + 1)]
        up = [(x0 + u, u * sqrt(max(0.0, 1 + t * u))) for u in ws]
        c.curve(up, color=col, width=1.4)
        c.curve([(x, -y) for x, y in up], color=col, width=1.4)
        c.point((x0, 0), r=2.0)
        c.label((x0, -2.1), rf"\lambda = {name}", pos="below", size="small", gap=4)
