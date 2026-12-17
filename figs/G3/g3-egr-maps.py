"""G3, Chapter 7, fig:egr-maps.

Three azimuthal maps of the cap of the unit sphere above the latitude 15 degrees (colatitude theta <= 75 degrees),
centred at the north pole. A point with colatitude theta and longitude lambda goes to f(theta) (cos lambda,
sin lambda) with f(theta) = 2 tan(theta/2) (stereographic, left), 2 sin(theta/2) (Lambert, middle) and theta
(equidistant, right). The ellipses are the images of the circles of angular radius 0.1 on the sphere centred at the
colatitudes 14, 28, 42, 56 and 69 degrees, six on each parallel. The thin lines are parallels every 15 degrees and
meridians every 60 degrees.

The method: the program checks the scale factors f'(theta) along the meridians and f(theta)/sin(theta) along the
parallels: they are equal for the stereographic map, their product is 1 for Lambert's map, and f' = 1 for the
equidistant map. It also checks that Lambert's ellipses have equal areas, and that the equidistant ellipses have the
radial extent 0.2, the diameter of the circles.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

EPS = 0.1
TMAX = math.radians(75)
MAPS = [lambda t: 2 * math.tan(t / 2), lambda t: 2 * math.sin(t / 2), lambda t: t]
CENTRES = [math.radians(d) for d in (14, 28, 42, 56, 69)]
LONS = [k * math.pi / 3 + math.pi / 6 for k in range(6)]


def scales(f, t, h=1e-6):
    return (f(t + h) - f(t - h)) / (2 * h), f(t) / math.sin(t)


def to_plane(f, p):
    t = math.acos(max(-1.0, min(1.0, p[2])))
    lam = math.atan2(p[1], p[0])
    return np.array([f(t) * math.cos(lam), f(t) * math.sin(lam)])


def small_circle(t0, l0, n=48):
    c = np.array([math.sin(t0) * math.cos(l0), math.sin(t0) * math.sin(l0), math.cos(t0)])
    e1 = np.array([math.cos(t0) * math.cos(l0), math.cos(t0) * math.sin(l0), -math.sin(t0)])
    e2 = np.array([-math.sin(l0), math.cos(l0), 0.0])
    return [math.cos(EPS) * c + math.sin(EPS) * (math.cos(s) * e1 + math.sin(s) * e2)
            for s in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def area(pts):
    x, y = np.asarray(pts).T
    return abs(float((x * np.roll(y, -1) - np.roll(x, -1) * y).sum())) / 2


for t in (0.2, 0.7, 1.2):
    a, b = scales(MAPS[0], t)
    assert abs(a - b) < 1e-8
    a, b = scales(MAPS[1], t)
    assert abs(a * b - 1) < 1e-8
    a, b = scales(MAPS[2], t)
    assert abs(a - 1) < 1e-8
areas = [area([to_plane(MAPS[1], p) for p in small_circle(t0, 0.3, 400)]) for t0 in CENTRES]
assert max(areas) / min(areas) - 1 < 1e-3
for t0 in CENTRES:
    rs = [np.linalg.norm(to_plane(MAPS[2], p)) for p in small_circle(t0, 0.3, 400)]
    assert abs(max(rs) - min(rs) - 2 * EPS) < 1e-4
ALT = ("Three round maps side by side, each with circles of latitude and straight meridians, and five rings of "
       "small shapes. Left: the shapes are circles that grow toward the edge. Middle: the shapes are ellipses, "
       "flattened along the radius toward the edge, all of about the same area. Right: the shapes are ellipses "
       "with equal width along the radius, stretched more and more along the circles toward the edge.")


@figure("g3-egr-maps", size=(FULL, 1.9), panels=3, share=True, alt=ALT)
def maps(*axs):
    for ax, f in zip(axs, MAPS):
        for d in (15, 30, 45, 60):
            ax.circle((0, 0), f(math.radians(d)), color="light", width=0.4)
        ax.circle((0, 0), f(TMAX), color="muted", width=0.6)
        for k in range(6):
            lam = k * math.pi / 3
            ax.segment((0, 0), (f(TMAX) * math.cos(lam), f(TMAX) * math.sin(lam)), color="light")
        for t0 in CENTRES:
            for l0 in LONS:
                ax.region([to_plane(f, p) for p in small_circle(t0, l0)], color="series1", k=0.45, edge="series1",
                          width=0.4)
        ax.point((0, 0), r=1.2)
