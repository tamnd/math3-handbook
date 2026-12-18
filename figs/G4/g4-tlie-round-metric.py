"""G4, Chapter 7, fig:tlie-round-metric.

Two panels. (a) Five circles on S^2 of the geodesic radius rho = 0.3, centred at the latitudes -90, -55, -20, 15 and
50 degrees on the meridian of longitude 0. (b) Their images under the stereographic chart
phi_N(x, y, z) = (x, y)/(1 - z), in which the round metric is 4 (du^2 + dv^2)/(1 + u^2 + v^2)^2. The projection
maps circles to circles, so each image is the circle on the segment between the images of the two points of the
meridian at the latitudes lat - rho and lat + rho, which are tan(pi/4 + (lat -+ rho)/2).

The program checks that the points of each image circle, sent back to the sphere, are at the geodesic distance rho
from the centre to 1e-9, that the image radii are about 0.151, 0.167, 0.228, 0.424 and 1.561, close to rho D/2 at
the image of the centre (0.150, 0.165, 0.224, 0.405 and 1.282), and that neighbouring circles do not overlap, on the
sphere or in the chart, since the centres are 35 degrees > 2 rho apart.
"""

import math

import numpy as np

from g4kit import Scene, grid, sphere, stereo_north, stereo_north_inv
from mhb.figlib import FULL, figure

RHO = 0.3
LATS = [math.radians(d) for d in (-90, -55, -20, 15, 50)]


def image_circle(lat):
    r0 = math.tan(math.pi / 4 + (lat - RHO) / 2)
    r1 = math.tan(math.pi / 4 + (lat + RHO) / 2)
    return np.array([(r0 + r1) / 2, 0.0]), (r1 - r0) / 2


IMAGES = [image_circle(lat) for lat in LATS]
for lat, (c, r) in zip(LATS, IMAGES):
    centre = sphere(0, lat)
    for t in np.linspace(0, 2 * math.pi, 73):
        p = stereo_north_inv(c + r * np.array([math.cos(t), math.sin(t)]))
        assert abs(math.acos(max(-1.0, min(1.0, p @ centre))) - RHO) < 1e-9
RADII = [r for _, r in IMAGES]
for r, want in zip(RADII, (0.151, 0.167, 0.228, 0.424, 1.561)):
    assert abs(r - want) < 1e-3, (r, want)
for lat, r, want in zip(LATS, RADII, (0.150, 0.165, 0.224, 0.405, 1.282)):
    u = stereo_north(sphere(0, lat))
    assert abs(RHO * (1 + u @ u) / 2 - want) < 1e-3
assert all(LATS[i + 1] - LATS[i] > 2 * RHO for i in range(4))
for (c0, r0), (c1, r1) in zip(IMAGES, IMAGES[1:]):
    assert c0[0] + r0 < c1[0] - r1


def sphere_circle(lat, n=97):
    """The circle of geodesic radius RHO about the point of latitude lat and longitude 0."""
    c = sphere(0, lat)
    e1 = np.array([-math.sin(lat), 0.0, math.cos(lat)])
    e2 = np.array([0.0, 1.0, 0.0])
    return [math.cos(RHO) * c + math.sin(RHO) * (math.cos(t) * e1 + math.sin(t) * e2)
            for t in np.linspace(0, 2 * math.pi, n)]


S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
ALT = ("Two panels. On the left, a sphere with five small circles of one size along a half circle from the bottom "
       "pole up towards the top. On the right, a plane with five circles centred on a horizontal half line from "
       "the origin; the circles grow from a small one at the origin to a large one far out.")


@figure("g4-tlie-round-metric", size=(FULL, 2.4), panels=2, view=(15, 12), share=False, ratios=(1, 1.8), alt=ALT)
def round_metric(a, b):
    s = Scene(a)
    s.surface(S, color="series4", edge="series4", width=0.05, k=(0.35, 0.88))
    s.curve([sphere(0, v) * 1.004 for v in np.linspace(-math.pi / 2, math.pi / 2, 91)], color="muted", width=0.5)
    for lat in LATS:
        s.curve(np.array(sphere_circle(lat)) * 1.01, color="series1", width=0.9, bias=0.25)
    s.draw()
    s = Scene(a)
    s.dot(np.array([0, 0, 1.01]), r=0.04)
    s.draw()
    a.label((0, 0, 1.02), "N", pos="above", size="footnotesize")
    b.view(-0.5, 5.3, -1.7, 1.7)
    b.line((-0.5, 0), (5.3, 0), color="light")
    for c, r in IMAGES:
        b.circle(c, r, color="series1", width=0.9)
    b.point((0, 0), r=1.2)
    b.label((0, -0.151), "0", pos="below", gap=2.5, size="footnotesize")
    b.label((5.2, 0), "u", pos="below", size="footnotesize")
