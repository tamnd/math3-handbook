"""N6, Chapter 8, fig:lsp-projection. The nearest point of a closed convex set.

C is the filled ellipse (x/1.6)^2 + (y/1)^2 <= 1, x = (2.3, 1.7) lies outside it, and y_0 is the nearest point of C,
found by a fine search over the boundary. The figure draws the segments from y_0 to x and to a point y of C, the
angle between them, and an arc of the circle about x through y_0 (dashed).

The program checks that no boundary point is nearer to x, that <x - y_0, y - y_0> <= 0 for all boundary points y,
and that the angle at y_0 to the chosen y is more than 90 degrees.
"""

import math

from mhb.figlib import figure

A, B = 1.6, 1.0
X = (2.3, 1.7)
N = 20000
BOUND = [(A * math.cos(2 * math.pi * i / N), B * math.sin(2 * math.pi * i / N)) for i in range(N)]


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


Y0 = min(BOUND, key=lambda p: dist(p, X))
D = dist(Y0, X)
assert (X[0] / A) ** 2 + (X[1] / B) ** 2 > 1
assert all(dist(p, X) >= D - 1e-12 for p in BOUND)
V = (X[0] - Y0[0], X[1] - Y0[1])
assert all(V[0] * (p[0] - Y0[0]) + V[1] * (p[1] - Y0[1]) <= 1e-4 for p in BOUND)
Y = (-0.6, -0.5)
assert (Y[0] / A) ** 2 + (Y[1] / B) ** 2 < 1
W = (Y[0] - Y0[0], Y[1] - Y0[1])
assert V[0] * W[0] + V[1] * W[1] < 0
DIR = math.degrees(math.atan2(Y0[1] - X[1], Y0[0] - X[0]))

ALT = ("A shaded ellipse C, a point x above it to the right, and the point y0 on the edge of C nearest to x. Segments "
       "join y0 to x and y0 to a point y inside C, and an arc marks the obtuse angle between them at y0. A dashed arc "
       "of the circle about x through y0 touches C at y0 and passes outside C.")


@figure("n6-lsp-projection", size=(2.8, 2.2), alt=ALT)
def projection(c):
    c.region(BOUND[::50], color="accent", k=0.8, edge="accent")
    c.label((-0.9, 0.2), "C", size="small")
    c.arc(X, D, DIR - 40, DIR + 40, color="muted", width=0.8, dash="dashed")
    c.segment(Y0, X, color="ink", width=0.9)
    c.segment(Y0, Y, color="ink", width=0.9)
    c.angle(Y0, X, Y, r=9)
    c.point(X, "x", pos="above right")
    c.point(Y0, "y_0", pos="below right")
    c.point(Y, "y", pos="below left")
