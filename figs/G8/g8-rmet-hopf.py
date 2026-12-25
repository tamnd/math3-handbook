"""G8, Chapter 1, fig:rmet-hopf.

Left: the sphere of radius 1/2 with the circle of the latitude 30 degrees and eight points on it. Right: the fibres of
the Hopf map pi = H/2 over these points, great circles of S^3 drawn in R^3 by the stereographic projection
(x1, x2, x3)/(1 - x4), on the torus over the circle, and a horizontal lift of the circle, a curve that crosses each
fibre at a right angle.

The points over the latitude 30 degrees have |z1|^2 = 3/4 and |z2|^2 = 1/4. The lift is z(t) = e^{iu} (c e^{i s^2 t},
s e^{-i c^2 t}) with c^2 = 3/4, s^2 = 1/4 and 0 <= t <= 2 pi; the turn u = 0.6 pi of the start puts the lift on the
side that the reader sees. The program checks that its velocity is orthogonal to iz,
that it covers the circle once, that its length is pi cos 30 = 2.7207, equal to that of the circle, and that it ends at
i z(0), a quarter of a turn further along the first fibre.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from rmetkit import Scene, grid, hopf, sphere, stereo_s3

LAT = math.radians(30)
C, S = math.sqrt(3) / 2, 0.5


START = 0.6 * math.pi


def lift(t):
    u = np.exp(1j * START)
    return u * C * np.exp(1j * S * S * t), u * S * np.exp(-1j * C * C * t)


TS = np.linspace(0, 2 * math.pi, 401)
length = 0.0
for t0, t1 in zip(TS, TS[1:]):
    t, h = (t0 + t1) / 2, 1e-5
    z, zp, zm = lift(t), lift(t + h), lift(t - h)
    d = [(p - m) / (2 * h) for p, m in zip(zp, zm)]
    assert abs(sum((np.conj(1j * a) * b).real for a, b in zip(z, d))) < 1e-9
    length += math.sqrt(sum(abs(b) ** 2 for b in d)) * (t1 - t0)
    assert np.allclose(hopf(*z), sphere(t, LAT), atol=1e-12)
assert abs(length - math.pi * math.cos(LAT)) < 1e-6 and abs(length - 2.7207) < 5e-5
start, end = lift(0), lift(2 * math.pi)
assert abs(end[0] - 1j * start[0]) < 1e-12 and abs(end[1] - 1j * start[1]) < 1e-12

N = 8
BASE = [2 * math.pi * k / N for k in range(N)]


def on_torus(a, b):
    """The point (C e^{ia}, S e^{ib}) in R^3."""
    return stereo_s3(C * np.exp(1j * a), S * np.exp(1j * b))


def fibre(t):
    a, b = S * S * t, -C * C * t
    return [on_torus(a + u, b + u) for u in np.linspace(0, 2 * math.pi, 181)]


ALT = ("Two panels. On the left, a sphere with eight dots on a circle of latitude in its upper half. On the right, a "
       "torus covered by eight circles that wind once around it each way, and a thicker curve that crosses all of "
       "them at right angles and starts and ends on the same circle, at two different points.")


@figure("g8-rmet-hopf", size=(FULL, 2.6), panels=2, ratios=(1, 1.7), view=(63, 50), share=False, alt=ALT)
def hopf_fig(a, b):
    s = Scene(a)
    s.surface(grid(lambda u, v: sphere(u, v, 0.5), 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18), color="muted",
              edge="muted", width=0.05, k=(0.75, 0.92))
    s.curve([sphere(t, LAT, 0.505) for t in np.linspace(0, 2 * math.pi, 121)], color="series2", width=1.0)
    for i, t in enumerate(BASE):
        s.dot(sphere(t, LAT, 0.51), r=0.022, color="ink" if i == 0 else "series1")
    s.draw()
    s = Scene(b)
    s.surface(grid(on_torus, 0, 2 * math.pi, 0, 2 * math.pi, 48, 36), color="muted", edge="muted", width=0.03,
              k=(0.75, 0.94))
    for i, t in enumerate(BASE):
        s.curve(fibre(t), color="ink" if i == 0 else "series1", width=0.9 if i == 0 else 0.7, bias=0.08)
    s.curve([stereo_s3(*lift(t)) for t in np.linspace(0, 2 * math.pi, 241)], color="series2", width=1.5, bias=0.1)
    for t in (0, 2 * math.pi):
        s.dot(stereo_s3(*lift(t)), r=0.05, color="series2", bias=0.3)
    s.draw()
