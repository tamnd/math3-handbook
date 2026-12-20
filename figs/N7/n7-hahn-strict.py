"""N7, Chapter 4, fig:hahn-strict. Strict separation of a closed convex set and a compact convex set, and a failure.

Left: A is the closed convex set y >= (x + 0.4)^2/2 + 0.8 and B is the closed disc of radius 0.55 about (1.4, -0.4).
The point a of A nearest to the centre q of B is found by ternary search along the boundary curve. With z = a - q, the
lines <z, .> = <z, a> and <z, .> = <z, q> + 0.55 |z| bound a strip that A and B do not enter. Right: A is the closed set
xy >= 1, x > 0, and B is the closed half-plane y <= 0. They are disjoint at distance 0, so no strip fits between them.
The program checks that a is nearest, that the two sets stay outside the strip, and the distance in the right panel.
"""

import math

from mhb.figlib import FULL, figure


def g(x):
    return (x + 0.4) ** 2 / 2 + 0.8


Q, R = (1.4, -0.4), 0.55


def dist_q(x):
    return math.hypot(x - Q[0], g(x) - Q[1])


lo, hi = -2.0, 3.0
for _ in range(200):
    m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
    if dist_q(m1) < dist_q(m2):
        hi = m2
    else:
        lo = m1
AX = (lo + hi) / 2
A = (AX, g(AX))
Z = (A[0] - Q[0], A[1] - Q[1])
NZ = math.hypot(*Z)


def h(p):
    return Z[0] * p[0] + Z[1] * p[1]


C1, C2 = h(Q) + R * NZ, h(A)
assert C1 < C2
XS = [i / 100 for i in range(-400, 401)]
assert all(h((x, g(x))) >= C2 - 1e-9 for x in XS)                           # A lies on the far side
assert all(h((Q[0] + R * math.cos(t / 50), Q[1] + R * math.sin(t / 50))) <= C1 + 1e-12 for t in range(315))
assert all(dist_q(x) >= dist_q(AX) - 1e-12 for x in XS)
assert min(abs(1 / x) for x in (10.0, 100.0, 1000.0)) < 2e-3                # xy >= 1 comes close to y = 0


def line_points(c, x0, x1):
    return [(x, (c - Z[0] * x) / Z[1]) for x in (x0, x1)]


ALT = ("Two panels. Left: a region above an upward parabola, the closed convex set A, and a disc B below it on the "
       "right. Two parallel tilted lines bound a band between them: A lies above the band and B below it. Right: "
       "the region above the curve y = 1/x for x > 0, and the half-plane below the horizontal axis. The curve comes "
       "closer and closer to the axis, so the only line between them is the axis itself, and no band fits.")


@figure("n7-hahn-strict", size=(FULL, 2.3), panels=2, share=False, aspect="equal", alt=ALT)
def strict(left, right):
    left.view(-2.2, 2.6, -1.3, 2.6)
    top = [(x, g(x)) for x in XS if g(x) <= 2.6]
    left.region(top + [(top[-1][0], 2.6), (top[0][0], 2.6)], color="series1", k=0.82)
    left.path(top, color="series1", width=0.9)
    left.circle(Q, R, color="series2", width=0.9, fill="series2!20")
    band = line_points(C1, -2.2, 2.6) + line_points(C2, 2.6, -2.2)
    left.region(band, color="muted", k=0.88)
    for c in (C1, C2):
        left.path(line_points(c, -2.2, 2.6), color="ink", width=0.7)
    left.segment(Q, A, color="ink", width=0.5, dash="dashed")
    left.point(A, r=1.2)
    left.label((-1.2, 2.2), "A", pos="center", size="footnotesize")
    left.label((Q[0] + 0.22, Q[1] - 0.2), "B", pos="center", size="footnotesize")
    left.caption = "closed and compact"
    right.view(-0.6, 4.2, -1.3, 2.6)
    xs = [0.385 + i * 0.02 for i in range(191)]
    curve = [(x, 1 / x) for x in xs]
    right.region(curve + [(xs[-1], 2.6), (xs[0], 2.6)], color="series1", k=0.82)
    right.path(curve, color="series1", width=0.9)
    right.region([(-0.6, 0), (4.2, 0), (4.2, -1.3), (-0.6, -1.3)], color="series2", k=0.82)
    right.path([(-0.6, 0), (4.2, 0)], color="series2", width=0.9)
    right.path([(0, -1.3), (0, 2.6)], color="muted", width=0.4)
    right.label((1.6, 1.8), "xy \\ge 1", pos="center", size="footnotesize")
    right.label((2.0, -0.7), "y \\le 0", pos="center", size="footnotesize")
    right.caption = "closed and closed"
