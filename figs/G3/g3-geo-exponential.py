"""G3, Chapter 8, fig:geo-exponential.

The exponential map of the unit sphere at the north pole p. Right: the tangent plane T_pS, with rays from 0 and the
circles of radius 0.6, 1.2, 1.8 and 2.4; the dashed circle has radius pi. Left: their images under exp_p, the
meridians and the geodesic circles, which are circles of latitude of length 2 pi sin r. The whole dashed circle goes
to the south pole.

The method: the program checks that exp_q(w) = cos|w| q + sin|w| w/|w| agrees with the geodesics found by the
Runge-Kutta method (alg:geo-integrate) from the point q = x(0, 0) of the equator, in twelve directions with |w| = 1.2,
to 1e-9, and that the images of the circles have lengths 2 pi sin r, by sums of chords, to 1e-4.
"""

import math

import numpy as np

from g3kit import Scene, grid
from geokit import SPHERE_SYMBOLS, geodesic, sphere
from mhb.figlib import FULL, figure

P = np.array([0.0, 0.0, 1.0])
E1, E2 = np.array([1.0, 0.0, 0.0]), np.array([0.0, 1.0, 0.0])


def exp_p(w):
    """exp at the north pole of the vector w = (w1, w2) in the basis E1, E2 of T_pS."""
    r = math.hypot(*w)
    if r == 0:
        return P
    return math.cos(r) * P + math.sin(r) * (w[0] * E1 + w[1] * E2) / r


q = sphere(0, 0)
for k in range(12):
    t = 2 * math.pi * k / 12
    a, b = 1.2 * math.cos(t), 1.2 * math.sin(t)
    y = geodesic(SPHERE_SYMBOLS, [0.0, 0.0, a, b], 1.0, 400)[-1]
    w = np.array([0.0, a, b])           # a x_u + b x_v at q = (1, 0, 0)
    assert np.linalg.norm(sphere(y[0], y[1]) - (math.cos(1.2) * q + math.sin(1.2) * w / 1.2)) < 1e-9
RADII = (0.6, 1.2, 1.8, 2.4)
th = np.linspace(0, 2 * math.pi, 2001)
for r in RADII:
    pts = np.array([exp_p((r * math.cos(t), r * math.sin(t))) for t in th])
    assert abs(np.linalg.norm(np.diff(pts, axis=0), axis=1).sum() - 2 * math.pi * math.sin(r)) < 1e-4
ALT = ("Two panels. Left: a ball with a point at its top; twelve curves run down from it like meridians, and four "
       "level circles cross them, small near the top, largest near the equator, small again near the bottom. "
       "Right: a flat disc with twelve rays from its centre and four evenly spaced circles, and a dashed circle "
       "around them all.")
VIEW = {"view": (-60, 20), "alt": ALT}


@figure("g3-geo-exponential", size=(FULL, 2.5), panels=2, ratios=(1.0, 1.0), share=False, **VIEW)
def exponential(a, b):
    s = Scene(a)
    s.surface(grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18), color="light", edge="muted",
              width=0.03, k=(0.15, 0.7))
    rs = np.linspace(0, 2.9, 59)
    for k in range(12):
        t = 2 * math.pi * k / 12
        s.curve([exp_p((r * math.cos(t), r * math.sin(t))) for r in rs], color="series1", width=0.7, bias=0.05)
    for r in RADII:
        s.curve([exp_p((r * math.cos(t), r * math.sin(t))) for t in th[::20]], color="series2", width=0.9,
                bias=0.05)
    s.dot(P, r=0.04, bias=0.2)
    s.draw()
    a.label(P, r"\mathbf{p}", pos="above")
    b.camera = None
    for k in range(12):
        t = 2 * math.pi * k / 12
        b.segment((0, 0), (2.9 * math.cos(t), 2.9 * math.sin(t)), color="series1", width=0.7)
    for r in RADII:
        b.path(np.c_[r * np.cos(th[::20]), r * np.sin(th[::20])], color="series2", width=0.9)
    b.path(np.c_[math.pi * np.cos(th[::20]), math.pi * np.sin(th[::20])], color="muted", width=0.6, dash="dashed")
    b.point((0, 0), r"\mathbf{0}", pos="below right", r=1.4)
