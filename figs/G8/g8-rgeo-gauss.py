"""G8, Chapter 3, fig:rgeo-gauss.

Geodesic circles and radial geodesics. (a) The ellipsoid with the half axes 2, 1.5 and 1: the radii 0.3, 0.6, ...,
1.5 and 16 radial geodesics. (b) The half-plane: around (0, 1) the radii 0.4, 0.8 and 1.2. The circle of radius r is
the Euclidean circle with the centre (0, cosh r) and the radius sinh r. The radial geodesics are the images of the
line t -> i e^t under the rotations z -> (cos(a) z + sin(a))/(-sin(a) z + cos(a)).

The program checks the right angles in both pictures.
"""

import cmath
import math

import numpy as np

from g8lcckit import Scene, ellipsoid, grid
from g8rgeokit import Quadric, fan, frame
from mhb.figlib import FULL, figure

S = Quadric()
P0 = ellipsoid(1.0, 0.75)
E1, E2 = frame(S, P0, (0, 0, 1))
M = 240
F = fan(S, P0, E1, E2, M, 1.5, 300)
for i in (60, 180, 300):
    for k in range(0, M, 7):
        d = F[(k + 1) % M][0][i] - F[k - 1][0][i]
        assert abs(d @ F[k][1][i]) / np.linalg.norm(d) < 2e-3


def ray(a, r):
    """The point at the distance r from i in the direction that makes the angle 2a with the vertical."""
    w = 1j * math.exp(r)
    z = (math.cos(a) * w + math.sin(a)) / (-math.sin(a) * w + math.cos(a))
    return np.array([z.real, z.imag])


for r in (0.4, 0.8, 1.2):
    for a in np.linspace(0, math.pi, 9)[:-1]:
        z, m = ray(a, r), np.array([0, math.cosh(r)])
        assert abs(math.dist(z, m) - math.sinh(r)) < 1e-12
        d = ray(a, r + 1e-6) - ray(a, r - 1e-6)
        n = z - m
        assert abs(d[0] * n[1] - d[1] * n[0]) / np.linalg.norm(d) / np.linalg.norm(n) < 1e-8
        assert abs(cmath.acosh(1 + ((z[0]) ** 2 + (z[1] - 1) ** 2) / (2 * z[1])).real - r) < 1e-9
ALT = ("On the left an ellipsoid with a point p, five closed curves around it and 16 curves from p that cross them. On "
       "the right three circles around the point p in the half-plane. Their centres move up as the radius grows. "
       "Circular arcs from p cross them at right angles.")


@figure("g8-rgeo-gauss", size=(FULL, 2.6), panels=2, ratios=(1.25, 1.0), share=False, view=(48, 30), alt=ALT)
def picture(a, b):
    s = Scene(a)
    s.surface(grid(ellipsoid, 0, math.pi, 0, 2 * math.pi, 20, 40), color="light", width=0.05, k=(0.35, 0.95))
    for k in range(0, M, 15):
        s.curve(F[k][0][::12], bias=0.3, color="muted", width=0.6)
    for i in (60, 120, 180, 240, 300):
        s.curve([F[k % M][0][i] for k in range(0, M + 1, 3)], bias=0.32, color="accent", width=1.1)
    s.draw()
    a.point(P0, r=1.6)
    a.label(F[187][0][90], "p", pos="center")  # between two rays and between the first two circles
    b.camera = None
    ts = np.linspace(0, 2 * math.pi, 97)[:-1]
    for k in range(16):
        b.path([ray(math.pi * k / 16, r) for r in np.linspace(0, 1.2, 25)], color="muted", width=0.6)
    for r in (0.4, 0.8, 1.2):
        b.path([(math.sinh(r) * math.cos(t), math.cosh(r) + math.sinh(r) * math.sin(t)) for t in ts], closed=True,
               color="accent", width=1.1)
    b.path([(-1.9, 0), (1.9, 0)], color="ink", width=0.8)
    b.label((1.9, 0), "y = 0", pos="above", size="footnotesize")
    b.point((0, 1), r=1.6)
    b.label(ray(-math.pi / 32, 0.6), "p", pos="center")
