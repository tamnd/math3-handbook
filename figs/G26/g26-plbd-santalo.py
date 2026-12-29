"""G26, Chapter 10, fig:plbd-santalo. Level lines of the polar volume of a triangle.

T has the vertices (0, 0), (1, 0), (0, 1). For z inside T the polar (T - z)° is the triangle of the solutions of
<v - z, y> = 1 for pairs of vertices v. With the barycentric coordinates x, y, 1 - x - y of z its area is
1/(2 x y (1 - x - y)); the program checks this against the polygon computation and checks the least value 13.5 at
the centroid. The level line Phi = L is the cubic x y (1 - x - y) = 1/(2L); for fixed x it gives a quadratic in y,
and the program traces the two roots between the ends where the discriminant vanishes.
"""

import math

import numpy as np

from mhb.figlib import figure

T = np.array([(0.0, 0.0), (1.0, 0.0), (0.0, 1.0)])
LEVELS = (15.0, 20.0, 30.0, 60.0)


def area(p):
    x, y = p[:, 0], p[:, 1]
    return 0.5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))


def phi_poly(z):
    p = T - np.asarray(z)
    q = [np.linalg.solve(np.array([p[k], p[(k + 1) % 3]]), np.ones(2)) for k in range(3)]
    return area(np.array(q))


def phi(z):
    x, y = z
    return 1 / (2 * x * y * (1 - x - y))


rng = np.random.default_rng(10)
for _ in range(200):
    x, y = rng.uniform(0.02, 0.96, 2)
    if x + y < 0.98:
        assert np.allclose(phi_poly((x, y)), phi((x, y)))
assert np.allclose(phi((1 / 3, 1 / 3)), 13.5)
g = np.linspace(0.01, 0.98, 300)
X, Y = np.meshgrid(g, g)
inside = X + Y < 0.99
assert np.min(1 / (2 * X[inside] * Y[inside] * (1 - X[inside] - Y[inside]))) >= 13.5 - 1e-9


def level(L, n=160):
    k = 1 / (2 * L)
    disc = lambda x: (1 - x) ** 2 - 4 * k / x
    # the ends: disc = 0 on (0, 1/3] and on [1/3, 1); disc(1/3) > 0 for L > 13.5
    def root(lo, hi):
        for _ in range(200):
            mid = (lo + hi) / 2
            if (disc(lo) < 0) == (disc(mid) < 0):
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
    x0, x1 = root(1e-9, 1 / 3), root(1 / 3, 1 - 1e-9)
    s = np.linspace(0, math.pi, n)
    xs = (x0 + x1) / 2 - (x1 - x0) / 2 * np.cos(s)
    d = np.sqrt(np.maximum(disc(xs), 0))
    up = np.column_stack([xs, ((1 - xs) + d) / 2])
    lo = np.column_stack([xs, ((1 - xs) - d) / 2])
    pts = np.vstack([up, lo[::-1]])
    assert np.allclose([phi(p) for p in pts], L, rtol=1e-6)
    return pts


CURVES = [level(L) for L in LEVELS]

ALT = ("A right triangle with the corners (0, 0), (1, 0) and (0, 1). Inside it four closed oval curves, one inside "
       "the next, around a dot at the centroid (1/3, 1/3). The curves come closer together near the sides.")


@figure("g26-plbd-santalo", size=(3.2, 2.9), alt=ALT)
def santalo(c):
    c.view(-0.12, 1.12, -0.12, 1.08)
    for pts in CURVES:
        c.path(pts, color="accent", width=0.8, closed=True)
    c.polygon(T, color="ink", width=0.8)
    c.point((1 / 3, 1 / 3), r=1.6)
    c.label((0, 0), "(0, 0)", pos="below left", size="footnotesize", gap=2)
    c.label((1, 0), "(1, 0)", pos="below", size="footnotesize", gap=3)
    c.label((0, 1), "(0, 1)", pos="left", size="footnotesize", gap=3)
    c.label((0.62, 0.62), "T", pos="center")
