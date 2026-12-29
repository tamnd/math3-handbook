"""G26, Chapter 7, fig:alfe-cone. The cone of the form x_1^2 - x_2^2 - x_3^2 and a line through a point inside it.

Panel (a): the double cone x_1^2 = x_2^2 + x_3^2 with the axis w = e_1 drawn upward, the circles at x_1 = 1 and
x_1 = -1, the two lines of the outline, and the shaded square of the plane x_1 = 0. The outline lines are the
generators where the normal of the cone is orthogonal to the eye: cos(t - azimuth) = tan(elevation).
Panel (b): the section by the plane of e_1 and e_2, with x_2 to the right and x_1 up. The cone meets it in the lines
x_1 = x_2 and x_1 = -x_2. The point y = (x_2, x_1) = (0.2, 1) has Q(y, y) > 0, and the line y + t x with
x = (1, 0.25) crosses the cone at the two real roots of q(t) = (1 + 0.25t)^2 - (0.2 + t)^2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AZ, EL = -60.0, 20.0
assert math.tan(math.radians(EL)) < 1
D = math.degrees(math.acos(math.tan(math.radians(EL))))
OUTLINE = [AZ + D, AZ - D]


def gen(t, s):
    """The point s (cos t, sin t, 1) of the cone, with the axis e_1 as the vertical coordinate."""
    a = math.radians(t)
    return (s * math.cos(a), s * math.sin(a), s)


# (b) the line through y and its two crossings with the cone
Y = np.array([0.2, 1.0])
X = np.array([1.0, 0.25])
qa = X[1] ** 2 - X[0] ** 2
qb = 2 * (Y[1] * X[1] - Y[0] * X[0])
qc = Y[1] ** 2 - Y[0] ** 2
assert qc > 0 and qb * qb - 4 * qa * qc > 0
ROOTS = sorted([(-qb + s * math.sqrt(qb * qb - 4 * qa * qc)) / (2 * qa) for s in (1, -1)])
assert math.isclose(ROOTS[0], -0.96) and math.isclose(ROOTS[1], 0.8 / 0.75)
CROSS = [Y + t * X for t in ROOTS]
for p in CROSS:
    assert math.isclose(abs(p[1]), abs(p[0]))

ALT = ("Two panels. Left: a double cone with a vertical axis w, two circles at heights 1 and -1, and a shaded "
       "horizontal square through the vertex. Right: two crossing lines through the origin at 45 degrees, the "
       "region above and below them shaded, a point y inside the upper region, and a line through y that leaves "
       "the shaded region at two points.")


@figure("g26-alfe-cone", size=(FULL, 2.5), panels=2, share=False, ratios=(1.0, 1.0), view=(AZ, EL), alt=ALT)
def cone(a, b):
    a.polygon3([(-1.3, -1.3, 0), (1.3, -1.3, 0), (1.3, 1.3, 0), (-1.3, 1.3, 0)], fill="muted", k=0.5,
               opacity=0.6, edge="muted")
    for h in (1.0, -1.0):
        ring = [gen(t, h) for t in range(0, 361, 6)]
        for p, q in zip(ring, ring[1:]):
            a.segment3(p, q, color="accent", width=0.9)
    for t in OUTLINE:
        a.segment3(gen(t, -1.0), gen(t, 1.0), color="accent", width=0.9)
    a.arrow3((0, 0, 0), (0, 0, 1.45), color="ink", label="w", pos="right")
    a.label((1.3, 1.3, 0), "x_1 = 0", pos="right")
    a.label((0, 0, 0.8), "Q > 0", pos="right")
    b.view(-1.5, 1.6, -1.35, 1.45)
    b.region([(0, 0), (1.3, 1.3), (-1.3, 1.3)], color="accent", k=0.75)
    b.region([(0, 0), (1.3, -1.3), (-1.3, -1.3)], color="accent", k=0.75)
    b.segment((-1.3, -1.3), (1.3, 1.3), color="accent")
    b.segment((-1.3, 1.3), (1.3, -1.3), color="accent")
    b.arrow((0, 0), (0, 1.4), color="muted", label="w", pos="left")
    p0, p1 = Y + (ROOTS[0] - 0.35) * X, Y + (ROOTS[1] + 0.3) * X
    b.segment(p0, p1, color="ink")
    b.point(Y, "y", pos="below")
    for p in CROSS:
        b.point(p, hollow=True)
    b.label((1.05, 0.0), "Q < 0", pos="center")
    b.label((0.0, -0.85), "Q > 0", pos="center")
