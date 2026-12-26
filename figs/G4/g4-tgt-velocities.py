"""G4, Chapter 2, fig:tgt-velocities.

The unit sphere with a point p of longitude -45 degrees and latitude 35 degrees, the patch of the tangent plane at p,
and three curves through p: the great circle cos t p + sin t v for a unit vector v of the tangent plane, the circle of
latitude through p, and a third curve that leaves p with the velocity v and then winds away, the normalization of
cos t p + sin t v + 0.3 (1 - cos 3t) w + 0.25 sin(2t)^2 v with w = p x v. The velocities of the great circle (equal to
that of the third curve) and of the circle of latitude are drawn at p.

The program checks by central differences that the great circle and the third curve have the velocity v at t = 0,
that the circle of latitude has a velocity orthogonal to p, and that all three curves stay on the sphere.
"""

import math

import numpy as np

from g4kit import Scene, grid, patch, sphere, tangent_frame
from mhb.figlib import FULL, figure

LON, LAT = math.radians(-45), math.radians(35)
P = sphere(LON, LAT)
E1, E2 = tangent_frame(P)
V = math.cos(0.9) * E1 + math.sin(0.9) * E2
W = np.cross(P, V)


def great(t):
    return math.cos(t) * P + math.sin(t) * V


def parallel(t):
    return sphere(LON + t / math.cos(LAT), LAT)


def winding(t):
    q = math.cos(t) * P + math.sin(t) * V + 0.3 * (1 - math.cos(3 * t)) * W + 0.25 * math.sin(2 * t) ** 2 * V
    return q / np.linalg.norm(q)


H = 1e-6
for c in (great, winding):
    assert np.allclose((c(H) - c(-H)) / (2 * H), V, atol=1e-8)
    for t in np.linspace(-1.2, 1.2, 25):
        assert abs(np.linalg.norm(c(t)) - 1) < 1e-12
dl = (parallel(H) - parallel(-H)) / (2 * H)
assert abs(dl @ P) < 1e-8 and np.allclose(dl, E1, atol=1e-8)

S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
ALT = ("A shaded sphere with a point p in its upper front part and a flat square of the tangent plane at p. Three "
       "curves pass through p: a great circle, a circle of latitude, and a curve that starts along the great circle "
       "and then bends away. Two arrows at p lie in the square: one along the great circle, the other along the "
       "circle of latitude.")


@figure("g4-tgt-velocities", size=(FULL * 0.8, 2.8), view=(-55, 22), alt=ALT)
def velocities(a):
    s = Scene(a)
    s.surface(S, color="series4", edge="series4", width=0.05, k=(0.3, 0.85))
    ts = np.linspace(-math.pi, math.pi, 241)
    s.curve([great(t) for t in ts], color="series1", width=0.9, bias=0.2)
    s.curve([sphere(u, LAT) for u in np.linspace(0, 2 * math.pi, 241)], color="series2", width=0.9, bias=0.2)
    s.curve([winding(t) for t in np.linspace(-0.2, 1.3, 120)], color="series3", width=0.9, bias=0.2)
    s.draw()
    s = Scene(a)
    s.surface(patch(P, E1, E2, 0.5, 1), color="muted", edge="muted", width=0.4, k=(0.75, 0.8), opacity=0.6)
    s.arrow(P, P + 0.6 * V, color="series1", width=1.1)
    s.arrow(P, P + 0.6 * E1, color="series2", width=1.1)
    s.dot(P, r=0.03)
    s.draw()
    a.label(P, r"\mathbf{p}", pos="below right", gap=5, halo=True)
    a.label(P + 0.6 * V, r"\mathbf{v}", pos="left", gap=5, color="series1", halo=True)
    a.label((0, 0, -1.05), "S^2", pos="below")
