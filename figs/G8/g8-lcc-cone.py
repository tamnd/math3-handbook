"""G8, Chapter 2, fig:lcc-cone.

Left: the unit sphere, the circle at phi = 60 degrees from the north pole, and the cone that touches the sphere along it.
Its tip is at the height 1/cos(phi) = 2 and its slant length is tan(phi) = 1.7321. Right: the cone cut open along the
segment over theta = 0 and rolled out, a sector of radius tan(phi) with the angle 2 pi cos(phi) = pi. The point theta
of the circle goes to the polar angle theta cos(phi) - pi.

The program checks that the transported vector on the sphere, written in the basis (north, east), is the constant
vector (1, 0) of the plane in the basis (to the tip, along the arc) of the sector.
"""

import math

import numpy as np

from g8lcckit import Scene, east, grid, north, sphere, transport
from mhb.figlib import FULL, figure

PHI, n = math.pi / 3, 2400
TIP, SLANT = np.array([0, 0, 1 / math.cos(PHI)]), math.tan(PHI)
assert abs(TIP[2] - 2) < 1e-12 and abs(np.linalg.norm(sphere(PHI, 1.0) - TIP) - SLANT) < 1e-12
assert abs(2 * math.pi * math.sin(PHI) / SLANT - math.pi) < 1e-12
S = transport(lambda t: sphere(PHI, t), north(PHI, 0), 0, 2 * math.pi, n)


def roll(t):
    a = t * math.cos(PHI) - math.pi
    return SLANT * np.array([math.cos(a), math.sin(a)]), np.array([-math.cos(a), -math.sin(a)]), np.array(
        [-math.sin(a), math.cos(a)])


for k in range(0, n + 1, 100):
    t = 2 * math.pi * k / n
    _, tip, along = roll(t)
    v = (S[k] @ north(PHI, t)) * tip + (S[k] @ east(t)) * along
    assert np.linalg.norm(v - [1, 0]) < 1e-6
ALT = ("Two panels. On the left, a sphere with a cone on it like a hat, which touches the sphere along a circle, with "
       "arrows along the circle and a thick line from the tip to the front. On the right, a half disc with arrows on "
       "its arc that all point to the right, from the first cut edge to the second.")


@figure("g8-lcc-cone", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.25), share=False, view=(-22, 18), alt=ALT)
def cone(a, b):
    s = Scene(a)
    s.surface(grid(sphere, 0, math.pi, 0, 2 * math.pi, 18, 36), color="light", width=0.05, k=(0.45, 0.9))
    s.draw()
    s.surface(grid(lambda r, t: TIP + r * (sphere(PHI, t) - TIP), 0.0, 1.0, 0, 2 * math.pi, 8, 36), color="accent",
              width=0.05, k=(0.6, 0.92), opacity=0.6)
    s.draw()
    a.curve([sphere(PHI, t) for t in np.linspace(-22 / 57.3 - 1.35, -22 / 57.3 + 1.35, 61)], color="ink", width=0.7)
    a.segment(TIP, sphere(PHI, 0), color="ink", width=1.5)
    for k in range(-2, 3):
        t = k * math.pi / 6
        j = k * n // 12 if k >= 0 else n + k * n // 12
        p = sphere(PHI, t)
        a.arrow(p, p + 0.5 * S[j], color="accent", width=1.1)
    p = sphere(PHI, 0)
    a.arrow(p, p + 0.5 * S[-1], color="accent", width=1.1)
    a.point(p, r=1.5)
    b.camera = None
    arc = [roll(t)[0] for t in np.linspace(0, 2 * math.pi, 121)]
    b.region([(0, 0)] + arc, color="accent", k=0.88)
    b.path(arc, color="ink", width=0.7)
    b.segment((0, 0), arc[0], color="ink", width=1.5)
    b.segment((0, 0), arc[-1], color="ink", width=1.5)
    for k in range(0, 13):
        q = roll(2 * math.pi * k / 12)[0]
        b.arrow(q, q + np.array([0.5, 0]), color="accent", width=1.1)
    b.point(arc[0], r=1.5)
    b.point(arc[-1], r=1.5)
    b.point((0, 0), r=1.5)
