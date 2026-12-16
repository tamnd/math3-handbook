"""G3, Chapter 4, fig:ffm-archimedes.

The unit sphere inside the cylinder Z of radius 1 about the z-axis, with -1 <= z <= 1. The zone of the sphere between
the heights 0.15 and 0.65 and the band of Z between the same heights are shaded. Arrows show the projection of
thm:ffm-archimedes, which moves the point (cos phi cos theta, cos phi sin theta, sin phi) horizontally to
(cos theta, sin theta, sin phi).

The method: the sphere and the cylinder are drawn as shaded faces in the order of depth, the cylinder seen through.
The program checks that the zone and the band both have the area 2 pi (0.65 - 0.15) = pi, the zone by a midpoint sum
of cos(phi) as in def:ffm-area.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import figure

Z0, Z1 = 0.15, 0.65
P0, P1 = math.asin(Z0), math.asin(Z1)


def sphere(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def cyl(u, z):
    return np.array([math.cos(u), math.sin(u), z])


n = 2000
vs = P0 + (np.arange(n) + 0.5) * (P1 - P0) / n
zone = 2 * math.pi * float(np.cos(vs).sum()) * (P1 - P0) / n
band = 2 * math.pi * (Z1 - Z0)
assert abs(zone - band) < 1e-6 and abs(band - math.pi) < 1e-12
A, B = math.radians(30), math.radians(-150)              # on the outline of the sphere seen from the view
ARROWS = [(A, 0.4), (A, -0.6), (A, 0.85), (B, 0.4), (B, -0.35), (B, 0.8)]
ALT = ("A sphere inside a vertical cylinder that touches it along the equator. A band around the sphere above the "
       "equator and the band of the cylinder at the same heights are shaded. Short horizontal arrows go from points "
       "of the sphere straight out to the cylinder.")


@figure("g3-ffm-archimedes", size=(3.0, 2.6), view=(-60, 18), alt=ALT)
def archimedes(ax):
    s = Scene(ax)
    s.surface(grid(sphere, 0, 2 * math.pi, -math.pi / 2, P0, 36, 12), color="muted", edge="light", width=0.05,
              k=(0.5, 0.95))
    s.surface(grid(sphere, 0, 2 * math.pi, P1, math.pi / 2, 36, 6), color="muted", edge="light", width=0.05,
              k=(0.5, 0.95))
    s.surface(grid(sphere, 0, 2 * math.pi, P0, P1, 36, 4), color="accent", edge="accent", width=0.05,
              k=(0.3, 0.8))
    for z0, z1, col, op in ((-1, Z0, "light", 0.25), (Z0, Z1, "accent", 0.35), (Z1, 1, "light", 0.25)):
        n0 = len(s.items)
        s.surface(grid(cyl, 0, 2 * math.pi, z0, z1, 36, 2), color=col, edge="muted", width=0.03, k=(0.6, 0.9),
                  opacity=op)
        s.items[n0:] = [(d + 0.15, kd, dat) for d, kd, dat in s.items[n0:]]
    for t in (-1, 1):
        s.curve([cyl(u, t) for u in np.linspace(0, 2 * math.pi, 73)], color="muted", width=0.5, bias=0.2)
    for th, z in ARROWS:
        p = sphere(th, math.asin(z))
        s.arrow(p, cyl(th, z), bias=3, color="ink", width=0.6)
    s.draw()
    ax.label(cyl(math.radians(-10), -1), "Z", pos="below right")
