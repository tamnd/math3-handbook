"""G4, Chapter 7, fig:tlie-opening.

Three panels. Each draws circles of one small radius rho = 0.3 for a metric, in a chart. (a) The round sphere in the
stereographic chart phi_N(x, y, z) = (x, y)/(1 - z): the images of the circles of geodesic radius rho centred at the
latitudes -90, -50, -15 and 20 degrees on one meridian, and at the same latitudes on the opposite meridian. The
stereographic projection maps circles to circles, so each image is the circle through the images of the two points of
the meridian at the latitudes lat +- rho. (b) The flat torus du^2 + dv^2 on the square [0, 2 pi]^2: equal circles.
(c) The torus of revolution with the radii a = 2 and b = 0.75, with the metric (a + b cos v)^2 du^2 + b^2 dv^2, in
the square [0, 2 pi]^2 of the angles (u, v): the ellipses g(w, w) = rho^2 of the metric at each centre, with the half axes
rho/(a + b cos v) in u and rho/b in v.

The program checks that the points of each circle of (a), sent back to the sphere, are at the geodesic distance rho
from its centre to 1e-9, and that the ellipses of (c) are widest in u at v = pi, the inner side of the ring, which is the middle row.
"""

import math

import numpy as np

from g4kit import stereo_north, stereo_north_inv, sphere
from mhb.figlib import FULL, figure

RHO = 0.3
A, B = 2.0, 0.75


def image_circle(lat, sign):
    """The centre and radius of the image under phi_N of the circle of radius RHO about the point of latitude lat on
    the meridian of longitude 0 (sign = 1) or pi (sign = -1)."""
    r0 = math.tan(math.pi / 4 + (lat - RHO) / 2)
    r1 = math.tan(math.pi / 4 + (lat + RHO) / 2)
    return np.array([sign * (r0 + r1) / 2, 0.0]), (r1 - r0) / 2


LATS = [math.radians(d) for d in (-90, -50, -15, 20)]
CIRCLES = []
for lat in LATS:
    for sign in ((1,) if lat == LATS[0] else (1, -1)):
        c, r = image_circle(lat, sign)
        centre = sphere(0 if sign > 0 else math.pi, lat)
        for t in np.linspace(0, 2 * math.pi, 37):
            p = stereo_north_inv(c + r * np.array([math.cos(t), math.sin(t)]))
            assert abs(math.acos(max(-1.0, min(1.0, p @ centre))) - RHO) < 1e-9
        CIRCLES.append((c, r))
assert abs(stereo_north(sphere(0, LATS[1]))[0] - math.tan(math.radians(20))) < 1e-12


def ellipse_axes(v):
    return RHO / (A + B * math.cos(v)), RHO / B


WIDTHS = [ellipse_axes(v)[0] for v in np.linspace(-math.pi, math.pi, 361)]
assert abs(max(WIDTHS) - ellipse_axes(math.pi)[0]) < 1e-12
ALT = ("Three panels. On the left, a plane with circles along a horizontal line: a small circle at the centre and "
       "larger circles farther out. In the middle, a square with a grid of equal circles. On the right, a square "
       "with a grid of ellipses, all taller than wide, which are widest along the middle row.")


def square(ax):
    ax.view(-0.3, 2 * math.pi + 0.3, -0.3, 2 * math.pi + 0.3)
    s = 2 * math.pi
    ax.path([(0, 0), (s, 0), (s, s), (0, s)], color="muted", width=0.5, closed=True)
    ax.label((s, 0), "u", pos="below", size="footnotesize")
    ax.label((0, s), "v", pos="left", size="footnotesize")


@figure("g4-tlie-opening", size=(FULL, 2.1), panels=3, share=False, alt=ALT)
def opening(a, b, c):
    a.view(-2.3, 2.3, -1.3, 1.3)
    a.line((-2.3, 0), (2.3, 0), color="light")
    for cen, r in CIRCLES:
        a.circle(cen, r, color="series1", width=0.8)
        a.point(cen, r=1.0)
    a.label((0, -0.151), "0", pos="below", gap=2.5, size="footnotesize")
    square(b)
    us = [math.pi / 4 + k * math.pi / 2 for k in range(4)]
    for u in us:
        for v in us:
            b.circle((u, v), RHO, color="series1", width=0.8)
    square(c)
    vs = [k * math.pi / 3 for k in range(1, 6)]
    for u in us:
        for v in vs:
            w, h = ellipse_axes(v)
            pts = [(u + w * math.cos(t), v + h * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 73)]
            c.path(pts, color="series1", width=0.8, closed=True)
