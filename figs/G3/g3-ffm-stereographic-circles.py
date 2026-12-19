"""G3, Chapter 4, fig:ffm-stereographic-circles.

Left: three circles on the unit sphere, cut by the planes a x + b y + c z = d with (a, b, c, d) = (0, 0, 1, 0.5),
(0.8, 0, -0.6, 0.3) and (0, 0.6, 0.8, 0.8). The third plane contains the north pole n. Right: their images under the
stereographic projection pi_n(x, y, z) = (x, y) / (1 - z): the circle of radius sqrt(3) about the origin, a circle
about (0.889, 0), and the line v = 4/3, with the unit circle dashed.

The method: the sphere is drawn as shaded faces in the order of depth, with the circles on it. The program checks that
the images of points of each circle satisfy 2 a u + 2 b v + c (r^2 - 1) = d (r^2 + 1) of exr:ffm-stereo-circles, and
the centre -(a, b) / (c - d) and the radius of the image circles.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure

PLANES = [(0.0, 0.0, 1.0, 0.5), (0.8, 0.0, -0.6, 0.3), (0.0, 0.6, 0.8, 0.8)]


def sphere(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def circle(a, b, c, d, n=721):
    """The circle of the sphere in the plane a x + b y + c z = d, for a unit normal (a, b, c) and |d| < 1."""
    m = np.array([a, b, c])
    e1 = np.cross(m, [0.0, 0.0, 1.0]) if abs(c) < 0.99 else np.array([1.0, 0.0, 0.0])
    e1 = e1 / np.linalg.norm(e1)
    e2 = np.cross(m, e1)
    r = math.sqrt(1 - d * d)
    return np.array([d * m + r * (math.cos(t) * e1 + math.sin(t) * e2) for t in np.linspace(0, 2 * math.pi, n)])


def proj(p):
    return np.array([p[0], p[1]]) / (1 - p[2])


IMAGES = []
for a, b, c, d in PLANES:
    assert abs(a * a + b * b + c * c - 1) < 1e-12
    pts = [p for p in circle(a, b, c, d) if 1 - p[2] > 1e-3]
    img = np.array([proj(p) for p in pts])
    r2 = (img ** 2).sum(axis=1)
    assert np.allclose(2 * a * img[:, 0] + 2 * b * img[:, 1] + c * (r2 - 1), d * (r2 + 1))
    if abs(c - d) > 1e-12:
        ctr = -np.array([a, b]) / (c - d)
        rad = math.sqrt(a * a + b * b + c * c - d * d) / abs(c - d)
        assert np.allclose(np.linalg.norm(img - ctr, axis=1), rad)
    IMAGES.append(img)
assert abs(math.sqrt(3) - np.linalg.norm(IMAGES[0][0])) < 1e-9
assert np.allclose(IMAGES[2][:, 1], 4 / 3)
L = 2.6
ALT = ("Two panels. Left: a sphere with three circles drawn on it, one of them passing through the north pole. Right: "
       "a plane with a dashed unit circle; the images are a large circle about the origin, a smaller circle to the "
       "right, and a horizontal straight line above the origin.")


@figure("g3-ffm-stereographic-circles", size=(FULL, 2.5), panels=2, share=False, view=(-60, 20), alt=ALT)
def circles(a, b):
    s = Scene(a)
    s.surface(grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 48, 24), color="accent", edge="accent",
              width=0.02, k=(0.15, 0.55))
    for pl in PLANES:
        s.curve(circle(*pl, n=121), color="ink", width=0.8, bias=0.05)
    s.dot((0, 0, 1), r=0.035, bias=0.1)
    s.draw()
    a.label((0, 0, 1), r"\mathbf{n}", pos="above", gap=4)
    b.axes(-L, L, -L, L, xlabel="", ylabel="", xticks=(), yticks=(), zero="")
    b.circle((0, 0), 1, color="muted", width=0.5, dash="dashed")
    for img in IMAGES:
        b.path(img[(np.abs(img) <= L).all(axis=1)], color="ink", width=0.8)
