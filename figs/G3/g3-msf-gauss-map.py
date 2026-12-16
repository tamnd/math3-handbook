"""G3, Chapter 11, fig:msf-gauss-map.

Left: Enneper's surface from the Weierstrass data f = 1, g = z (ex:msf-enneper-data) on the disc r <= 1.2, with the
circles r = 0.4, 0.8, 1.2 and six rays. Right: the unit sphere seen from below, with the image of the disc under the
Gauss map, a cap around the south pole, and the images of the circles and the rays.

The method: by eq:msf-normal the Gauss map is N = sigma(g), with sigma the chart eq:rsf-stereo-inverse. The program
checks at some points that sigma(u + iv) is the unit normal x_u x x_v / |x_u x x_v| of the surface, that the cap
reaches the height (1.2^2 - 1)/(1.2^2 + 1) = 0.1803, and that the images of a circle and a ray meet at a right angle.
"""

import math

import numpy as np

from g3kit import Scene, grid, partials, unit_normal
from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

R = 1.2
CIRCLES = (0.4, 0.8, 1.2)
RAYS = [k * math.pi / 3 for k in range(6)]


def x(u, v):
    return 0.5 * np.array([u - u ** 3 / 3 + u * v * v, -v + v ** 3 / 3 - u * u * v, u * u - v * v])


def sigma(u, v):
    w = u * u + v * v
    return np.array([2 * u, 2 * v, w - 1]) / (1 + w)


def pol(f):
    return lambda r, t: f(r * math.cos(t), r * math.sin(t))


for u, v in ((0.3, -0.5), (1.0, 0.4), (-0.7, 0.9)):
    assert np.linalg.norm(unit_normal(x, u, v) - sigma(u, v)) < 1e-8
    a, b = partials(pol(sigma), math.hypot(u, v), math.atan2(v, u))
    assert abs(a @ b) < 1e-8
assert abs(sigma(R, 0)[2] - 0.1803) < 5e-5
ALT = ("Two panels. Left: a saddle shaped disc with three closed curves around its centre and six curves from the "
       "centre to the edge. Right: a sphere seen from below with a coloured cap around its lowest point that reaches "
       "a little above the equator. On the cap are three circles of latitude and six meridians.")


@figure("g3-msf-gauss-map", size=(FULL, 2.3), panels=2, share=False, view=(-50, 25), alt=ALT)
def gauss_map(a, b):
    s = Scene(a)
    s.surface(grid(pol(x), 0, R, 0, 2 * math.pi, 12, 64), color="accent", edge="accent", width=0.04, k=(0.2, 0.85))
    ts = np.linspace(0, 2 * math.pi, 129)
    rs = np.linspace(0, R, 41)
    for r in CIRCLES:
        s.curve([pol(x)(r, t) for t in ts], color="ink", width=0.8, bias=0.03)
    for t in RAYS:
        s.curve([pol(x)(r, t) for r in rs], color="ink", width=0.8, bias=0.03)
    s.draw()
    b.camera = Camera(-50, -25)
    s = Scene(b)
    eye = s.cam.eye
    s.surface(grid(pol(sigma), 0, R, 0, 2 * math.pi, 12, 64), color="accent", edge="accent", width=0.04,
              k=(0.2, 0.85))
    top = math.acos(sigma(R, 0)[2])
    sph = lambda p, t: np.array([math.sin(p) * math.cos(t), math.sin(p) * math.sin(t), math.cos(p)])
    s.surface(grid(sph, 0, top, 0, 2 * math.pi, 10, 64), color="muted", edge="muted", width=0.03, k=(0.6, 0.9))

    def front(pts):
        for p, q in zip(pts[:-1], pts[1:]):
            if (p + q) @ eye > 0:
                s.curve([p, q], color="ink", width=0.8, bias=0.03)

    for r in CIRCLES:
        front([pol(sigma)(r, t) for t in ts])
    for t in RAYS:
        front([pol(sigma)(r, t) for r in rs])
    s.draw()
