"""G27, Chapter 9, fig:anrs-dugundji. The cover of X \\ A by the balls B(x, d(x, A) / 2).

A is a closed polygon in the plane. For nine points x outside A the figure draws the ball B_x of radius d(x, A) / 2
and a segment from x to a point a_x of A, taken from a finite sample of the boundary of A. The program computes
d(x, A) as the least distance from x to an edge, checks that x lies outside A, that the boundary circle of each ball
stays outside A at a distance above 0, and that d(x, a_x) < 2 d(x, A).
"""

import math

from mhb.figlib import FULL, figure

A = [(-2.4, -0.65), (2.4, -0.65), (2.4, -0.35), (1.1, -0.05), (0.2, -0.45), (-1.0, 0.0), (-2.4, -0.3)]
EDGES = list(zip(A, A[1:] + A[:1]))


def seg_dist(p, a, b):
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = max(0.0, min(1.0, ((p[0] - ax) * dx + (p[1] - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(p[0] - ax - t * dx, p[1] - ay - t * dy)


def inside(p):
    c = False
    for (x0, y0), (x1, y1) in EDGES:
        if (y0 > p[1]) != (y1 > p[1]) and p[0] < x0 + (p[1] - y0) * (x1 - x0) / (y1 - y0):
            c = not c
    return c


def dist(p):
    return 0.0 if inside(p) else min(seg_dist(p, a, b) for a, b in EDGES)


SAMPLE = []
for a, b in EDGES:
    m = max(1, math.ceil(math.dist(a, b) / 0.2))
    SAMPLE += [(a[0] + (b[0] - a[0]) * k / m, a[1] + (b[1] - a[1]) * k / m) for k in range(m)]

Y_EDGE = -0.05 + (1.8 - 1.1) / (2.4 - 1.1) * (-0.35 + 0.05)
Y_LEFT = -0.45 * (-0.55 + 1.0) / 1.2
XS = [(-0.55, Y_LEFT + h) for h in (1.2, 0.6, 0.3, 0.15, 0.075)] + [(1.8, Y_EDGE + h) for h in (1.0, 0.5, 0.25, 0.125)]
BALLS = []
for x in XS:
    d = dist(x)
    assert d > 0
    r = d / 2
    for k in range(72):
        t = 2 * math.pi * k / 72
        q = (x[0] + r * math.cos(t), x[1] + r * math.sin(t))
        assert not inside(q) and dist(q) >= r - 1e-9
    ax = min(SAMPLE, key=lambda s: math.dist(s, x))
    assert math.dist(x, ax) < 2 * d
    BALLS.append((x, r, ax))
assert sorted(round(2 * r, 3) for _, r, _ in BALLS)[0] < 0.08

ALT = ("A grey region A at the bottom with a jagged upper edge. Above it are nine circles in two columns. In each column "
       "the circles get smaller as their centres come down towards A, and no circle reaches A. A short segment joins "
       "the centre of each circle to a point on the edge of A.")


@figure("g27-anrs-dugundji", size=(FULL * 0.85, 2.2), panels=1, alt=ALT)
def plot(c):
    c.region(A, color="muted", k=0.6, edge="ink", width=0.8)
    c.label((-1.7, -0.42), "A", pos="center", size="footnotesize")
    for x, r, ax in BALLS:
        c.circle(x, r, color="accent", width=0.8)
        c.segment(x, ax, color="ink", width=0.5)
        c.point(x, r=0.9)
        c.point(ax, r=0.7, color="muted")
    x, r, ax = BALLS[0]
    c.label(x, "x", pos="right", size="footnotesize")
    c.label((x[0] + r * 0.72, x[1] + r * 0.72), "B_x", pos="above right", size="footnotesize", color="accent")
    c.label(ax, "a_x", pos="below left", size="footnotesize")
    c.view(-2.5, 2.5, -0.7, 1.75)
