"""G26, Chapter 8, fig:isym-bonnesen. A convex polygon P and a circle of radius t that meets its boundary.

The circle has the centre x = (1.45, 1.15) inside P and the radius t = 1.6. The program checks that P is convex, that
r <= 2A/L < t (a disc of radius r in P gives A >= rL/2) and that t < diam(P)/2 <= R, so r < t < R. It finds the
points where the circle meets the boundary of P and checks that there are four.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

P = [(0.0, 0.0), (3.0, 0.0), (3.6, 1.6), (2.2, 2.8), (0.3, 2.1)]
X = (1.45, 1.15)
T = 1.6


def area(p):
    return 0.5 * sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))


def turn(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


assert all(turn(P[i], P[(i + 1) % 5], P[(i + 2) % 5]) > 0 for i in range(5))
assert all(turn(P[i], P[(i + 1) % 5], X) > 0 for i in range(5))
L = sum(math.dist(P[i], P[(i + 1) % 5]) for i in range(5))
DIAM = max(math.dist(p, q) for p in P for q in P)
assert 2 * area(P) / L < T < DIAM / 2


def meets():
    out = []
    for i in range(5):
        a, b = np.array(P[i]), np.array(P[(i + 1) % 5])
        d, f = b - a, a - np.array(X)
        A, B, C = d @ d, 2 * f @ d, f @ f - T * T
        D = B * B - 4 * A * C
        if D < 0:
            continue
        for s in ((-B - math.sqrt(D)) / (2 * A), (-B + math.sqrt(D)) / (2 * A)):
            if 0 <= s < 1:
                out.append(tuple(a + s * d))
    return out


M = meets()
assert len(M) == 4
assert np.allclose([math.dist(m, X) for m in M], T)
CIRC = [(X[0] + T * math.cos(2 * math.pi * k / 180), X[1] + T * math.sin(2 * math.pi * k / 180)) for k in range(180)]

ALT = ("A convex pentagon P, shaded, and a circle with its centre x inside the pentagon. A radius of length t is "
       "drawn from x. The circle leaves the pentagon on two sides and comes back, so it meets the boundary of P in "
       "four marked points.")


@figure("g26-isym-bonnesen", size=(WIDE * 0.75, 2.4), alt=ALT)
def bonnesen(a):
    a.view(-0.15, 3.8, -0.5, 3.05)
    a.region(P, color="accent", k=0.35, edge="ink")
    a.polygon(CIRC, color="ink", width=0.7)
    a.point(X, "x", pos="below")
    q = (X[0] + T * math.cos(math.radians(120)), X[1] + T * math.sin(math.radians(120)))
    a.segment(X, q, color="ink", width=0.5)
    a.label(((X[0] + q[0]) / 2, (X[1] + q[1]) / 2), "t", pos="right", size="footnotesize")
    for m in M:
        a.point(m, color="accent")
    a.label((3.3, 1.5), "P", pos="center")
