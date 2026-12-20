"""N7, Chapter 5, fig:omap-projection. An oblique projection of the plane.

P projects onto the first axis M along the line N through (cos 30 deg, sin 30 deg): P(x, y) = (x - y cot 30 deg, 0)
= (x - sqrt(3) y, 0). With the Euclidean norm, the largest |P v| on the unit circle is 2, at v = (1, -sqrt(3))/2,
where P v = (2, 0). The program checks P^2 = P, that P is 0 on N, and the maximum of |P v| on a grid of the circle.
"""

import math

from mhb.figlib import figure

C3 = math.sqrt(3)


def P(p):
    return (p[0] - C3 * p[1], 0.0)


for p in [(0.3, 0.7), (-1.2, 0.4), (2, -1)]:
    assert P(P(p)) == P(p)
assert abs(P((math.cos(math.pi / 6), math.sin(math.pi / 6)))[0]) < 1e-15
best = max(abs(P((math.cos(2 * math.pi * i / 3600), math.sin(2 * math.pi * i / 3600)))[0]) for i in range(3600))
assert abs(best - 2) < 1e-6
V = (0.5, -C3 / 2)
assert abs(P(V)[0] - 2) < 1e-12

ALT = ("The plane with the unit circle. The first axis is labelled M, and a line N through the origin makes an angle "
       "of 30 degrees with it. A point v on the circle, below the first axis, is moved along a dashed line parallel to "
       "N to the point P v = (2, 0) on M, twice as far from the origin as v.")


@figure("n7-omap-projection", size=(2.6, 2.0), aspect="equal", alt=ALT)
def projection(c):
    c.view(-1.5, 2.5, -1.2, 1.25)
    c.line((-1.5, 0), (2.5, 0), color="series1", width=0.9)
    c.line((-1.5, -1.5 / C3), (2.0, 2.0 / C3), color="series2", width=0.9)
    c.circle((0, 0), 1, color="ink", width=0.7)
    c.segment(V, (2, 0), color="muted", width=0.6, dash="dashed")
    c.point(V, r=1.4)
    c.label(V, "v", pos="below", size="scriptsize", gap=3)
    c.point((2, 0), r=1.5, color="series3")
    c.label((2, 0), "Pv = (2, 0)", pos="above", size="scriptsize", color="series3", gap=3)
    c.label((-1.3, 0), "M", pos="above", size="footnotesize", color="series1", gap=2)
    c.label((1.9, 1.9 / C3), "N", pos="above left", size="footnotesize", color="series2", gap=2)
    c.angle((0, 0), (1, 0), (C3 / 2, 0.5), label=r"30^\circ", r=16)
