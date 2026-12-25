"""N9, Chapter 9, fig:phj-parabola. The normals of x2 = x1^2 and the focal curve (-4a^3, 3a^2 + 1/2).

The program checks the focal points from the curvature, the first focal distance 1/2 at the vertex, the equation
16 (x2 - 1/2)^3 = 27 x1^2, and the distance of (0, h) to the parabola: h for h <= 1/2, sqrt(h - 1/4) for h >= 1/2.
"""

import math

from mhb.figlib import FULL, figure


def focal(a):
    return (-4 * a**3, 3 * a * a + 0.5)


def radius(a):
    return (1 + 4 * a * a) ** 1.5 / 2


for k in range(-10, 11):
    a = k / 10
    n = math.sqrt(1 + 4 * a * a)
    q = (a - 2 * a / n * radius(a), a * a + radius(a) / n)
    assert math.dist(q, focal(a)) < 1e-12
    assert abs(16 * (q[1] - 0.5) ** 3 - 27 * q[0] ** 2) < 1e-9
assert focal(0) == (0, 0.5) and radius(0) == 0.5 == min(radius(k / 100) for k in range(-100, 101))
for h in (0.2, 0.5, 0.9, 2.0):
    d = min(math.hypot(k / 10000, (k / 10000) ** 2 - h) for k in range(20001))
    assert abs(d - (h if h <= 0.5 else math.sqrt(h - 0.25))) < 1e-7

ALT = ("A parabola that opens upward, and straight segments that start at right angles from it on the inner side. "
       "They end on a curve with two branches, which meet in a sharp point on the axis, a short way above the vertex. "
       "A dashed vertical line goes up from this point.")


@figure("n9-phj-parabola", size=(FULL * 0.75, 2.0), alt=ALT)
def draw(c):
    for k in range(-10, 11):
        a = k / 10
        c.segment((a, a * a), focal(a), color="muted", width=0.5)
    c.segment((0, 0.5), (0, 3.6), color="ink", width=1.0, dash="dashed")
    c.curve([(x / 50, (x / 50) ** 2) for x in range(-94, 95)], color="ink", width=1.6)
    c.curve([focal(k / 60) for k in range(-60, 61)], color="accent", width=1.4)
    c.point((0, 0.5), color="accent", r=1.7)
    c.label((1.88, 1.88**2), "x_2 = x_1^2", pos="right", size="scriptsize", gap=3)
