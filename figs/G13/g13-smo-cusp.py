"""G13, Chapter 10, fig:smo-cusp. The dimension of the fibre of the differentials along the cusp y^2 = x^3."""

import math

from mhb.figlib import figure, tint


def dimension(x, y):                                 # two generators dx, dy and the one relation 2y dy = 3x^2 dx
    return 2 - (1 if abs(2 * y) + abs(3 * x * x) > 1e-9 else 0)


TS = [-1.0, -0.7, 0.7, 1.0]
END = 1.15
assert dimension(0, 0) == 2 and all(dimension(t ** 2, t ** 3) == 1 for t in TS)
ALT = ("At the left the cusp y squared = x cubed with its point at the origin. Four points on the two branches carry a tangent segment "
       "and the number 1. The origin carries a small square with two arrows and the number 2. At the right the dimension is a "
       "graph over the parameter t of the point (t squared, t cubed): it is 1 for t different from 0, and 2 for t = 0.")


@figure("g13-smo-cusp", size=(4.0, 2.4), panels=2, ratios=(1.0, 1.25), alt=ALT)
def cusp(c, g):
    s = 0.27
    c.path([(-s, -s), (s, -s), (s, s), (-s, s)], color="muted", width=0.5, closed=True, fill=tint("accent", 0.85), layer=0)
    c.curve([(t * t, t ** 3) for t in [i / 60 * END for i in range(-60, 61)]], color="accent")
    c.arrow((0, 0), (s, 0), width=0.8)
    c.arrow((0, 0), (0, s), width=0.8)
    c.point((0, 0), color="ink")
    c.label((-s, 0), "2", pos="left", gap=4)
    for t in TS:
        x, y, dx, dy = t * t, t ** 3, 2 * t, 3 * t * t
        n = math.hypot(dx, dy) * (1 if t > 0 else -1)
        ux, uy = 0.2 * dx / n, 0.2 * dy / n
        c.segment((x - ux, y - uy), (x + ux, y + uy), color="ink", width=0.9)
        c.point((x, y), color="ink")
        c.label((x, y), "1", pos="below right" if t > 0 else "above right", gap=5)
    c.label((0.1, 1.2), "y^2 = x^3", pos="center", size="footnotesize", color="accent")
    low = -1.0
    g.arrow((-END - 0.2, low), (END + 0.3, low), width=0.7)
    g.label((END + 0.3, low), "t", pos="right", gap=3)
    for k in (1, 2):
        g.segment((-END - 0.2, low + k), (END, low + k), color="light", width=0.5, layer=0)
        g.label((-END - 0.2, low + k), str(k), pos="left", gap=4, size="footnotesize")
    g.label((-END - 0.2, low), "0", pos="left", gap=4, size="footnotesize")
    g.segment((-END, low + 1), (END, low + 1), color="accent", width=1.3)
    g.point((0, low + 1), color="accent", hollow=True, r=2.4)
    g.point((0, low + dimension(0, 0)), color="accent", r=2.4)
    g.segment((0, low - 0.05), (0, low + 0.05), width=0.6)
    g.label((0, low), "0", pos="below", gap=4, size="footnotesize")
