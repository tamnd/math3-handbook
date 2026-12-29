"""C17, Chapter 1, fig:csep-cone-order. The cone order of the Bishop-Phelps theorem in the plane.

C is the ellipse z_1^2/4 + z_2^2 <= 1, f(z) = z_2 has the norm 1, and k = 0.9. The cone K = {z : k |z| <= f(z)} is
the set z_2 >= (k / sqrt(1 - k^2)) |z_1|. From x = (1.2, -0.5) the point x_0 of C that is maximal over x in the order
of K is the point of (x + K) and C with the largest f; it lies where the ellipse meets the left edge of x + K. The
program finds x_0 by bisection, and checks on a grid that no other point z of C has z - x_0 in K, so that
(x_0 + K) and C meet only at x_0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

K = 0.9
S = K / math.sqrt(1 - K * K)            # the slope of the edges of K
X = np.array([1.2, -0.5])


def in_c(z):
    return z[0] ** 2 / 4 + z[1] ** 2 <= 1 + 1e-12


def in_k(z):
    return K * math.hypot(z[0], z[1]) <= z[1] + 1e-12


assert in_c(X)
# the upper half of the ellipse meets the left edge z_2 = x_2 + S (x_1 - z_1) at one point: bisection on z_1
lo, hi = 0.0, X[0]                      # at z_1 = 0 the ellipse is under the edge; at z_1 = x_1 it is above it
g = lambda t: math.sqrt(1 - t * t / 4) - (X[1] + S * (X[0] - t))
assert g(lo) < 0 < g(hi)
for _ in range(80):
    m = (lo + hi) / 2
    lo, hi = (lo, m) if g(m) > 0 else (m, hi)
X0 = np.array([hi, math.sqrt(1 - hi * hi / 4)])
assert in_k(X0 - X) and abs(X0[0] ** 2 / 4 + X0[1] ** 2 - 1) < 1e-12
# f is largest at x_0 on (x + K) and C, and x_0 + K meets C only near x_0
for z1 in np.linspace(-2, 2, 161):
    for z2 in np.linspace(-1, 1, 81):
        z = np.array([z1, z2])
        if in_c(z) and in_k(z - X):
            assert z[1] <= X0[1] + 1e-9
        if in_c(z) and in_k(z - X0):
            assert np.linalg.norm(z - X0) < 0.03
W = (-2.2, 2.2, -1.15, 2.0)
ELL = [(2 * math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 181)]


def cone_at(v, top):
    """The cone v + K cut at the height top, as a triangle."""
    h = top - v[1]
    return [tuple(v), (v[0] + h / S, top), (v[0] - h / S, top)]


ALT = ("An ellipse C, shaded, with its outline drawn on top. A point x low in it on the right is the corner of a narrow "
       "upward cone, shaded light. The cone leaves the ellipse at the top, a little right of the centre, and the last "
       "point of the ellipse in this cone, x_0, is marked there. The cone with corner x_0, shaded darker, lies above "
       "the ellipse and touches it only at x_0.")


@figure("c17-csep-cone-order", size=(FULL, 2.4), alt=ALT)
def cone_order(p):
    p.view(*W)
    p.region(ELL, color="muted", edge="ink")
    p.region(cone_at(X, W[3]), color="accent", edge="accent")
    p.region(cone_at(X0, W[3]), color="accent", k=0.5, edge="accent")
    p.curve(ELL, color="ink", width=0.6)
    p.point(tuple(X), r=1.7)
    p.label(tuple(X), "x", pos="right", gap=3)
    p.point(tuple(X0), r=1.7, color="accent")
    p.label(tuple(X0), "x_0", pos=150, gap=5)
    p.label((-1.3, -0.25), "C", pos="center")
    p.label((1.55, 1.5), "x + K", pos="center")
    p.label((X0[0], 1.8), "x_0 + K", pos="center")
