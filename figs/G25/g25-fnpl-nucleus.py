"""G25, Chapter 5, fig:fnpl-nucleus. The tangents of an oval for even and for odd n.

Left: a diagram for n = 4, five points of an oval and the five tangents through the nucleus N. Right: the ellipse
x^2/4 + y^2 = 1, the point Q = (0, 2) on the two tangents that touch at (-sqrt 3, 1/2) and (sqrt 3, 1/2), and the
point R inside. The program checks that the two lines touch the ellipse.
"""

import math

from mhb.figlib import FULL, figure

N = (0.0, 2.2)
OVAL = [(-1.6, 0.25), (-0.8, -0.35), (0.0, -0.55), (0.8, -0.35), (1.6, 0.25)]
Q, R = (0.0, 2.0), (0.6, -0.3)
T = [(-math.sqrt(3), 0.5), (math.sqrt(3), 0.5)]
for x, y in T:
    assert abs(x * x / 4 + y * y - 1) < 1e-12
    # the tangent at (x, y) is x X / 4 + y Y = 1, and it passes through Q
    assert abs(x * Q[0] / 4 + y * Q[1] - 1) < 1e-12
assert R[0] ** 2 / 4 + R[1] ** 2 < 1

ALT = ("Two panels. Left: five points in a flat arc below a point N, and five lines from N, each through one of the "
       "five points and a little beyond it. Right: an ellipse, a point Q above it with two lines that touch the "
       "ellipse on the left and on the right, and a point R inside the ellipse.")


def beyond(p, q, k):
    return (p[0] + (1 + k) * (q[0] - p[0]), p[1] + (1 + k) * (q[1] - p[1]))


@figure("g25-fnpl-nucleus", size=(FULL * 0.9, 2.6), panels=2, alt=ALT)
def plot(a, b):
    for p in OVAL:
        a.segment(N, beyond(N, p, 0.25), color="muted", width=0.8)
    for p in OVAL:
        a.point(p, r=2.2, color="accent")
    a.point(N, "N", pos="above", r=2.2)
    pts = [(2 * math.cos(t), math.sin(t)) for t in [2 * math.pi * k / 180 for k in range(181)]]
    b.curve(pts, closed=True)
    for p in T:
        b.segment(Q, beyond(Q, p, 0.35), color="muted", width=0.8)
        b.point(p, r=1.8, color="accent")
    b.point(Q, "Q", pos="above", r=2.2)
    b.point(R, "R", pos="right", r=2.2)
