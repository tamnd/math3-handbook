"""G9, Chapter 2, fig:trnv-double-point. Two sheets and two arcs in space.

(a) The sheets z = 0.18 (x^2 - y^2) and x = 0.25 sin(1.6 y) - 0.25 z cross along the curve of their common points. (b) Two
arcs that meet at the origin, and one of them pushed by the vector (0, 0, 0.3). The program checks that the drawn curve
lies on both sheets, that the sheets are transverse along it, that the arcs meet at the origin, and that the pushed arc
has a positive distance from the other arc.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint


def flat(x, y):
    return np.array([x, y, 0.18 * (x * x - y * y)])


def upright(y, z):
    return np.array([0.25 * math.sin(1.6 * y) - 0.25 * z, y, z])


def common(y):
    z = 0.0
    for _ in range(60):
        z = flat(upright(y, z)[0], y)[2]
    return upright(y, z)


LINE = np.array([common(y) for y in np.linspace(-1, 1, 41)])
for x, y, z in LINE:
    assert np.allclose(flat(x, y), (x, y, z), atol=1e-9)
    n1 = np.array([-0.36 * x, 0.36 * y, 1.0])
    n2 = np.array([1.0, -0.4 * math.cos(1.6 * y), 0.25])
    assert np.linalg.norm(np.cross(n1, n2)) > 0.5

TS = np.linspace(-1, 1, 81)
ONE = np.array([[t, 0.45 * t, 0.35 * t * t] for t in TS])
TWO = np.array([[0.55 * t, -0.9 * t, -0.4 * t * t + 0.25 * t] for t in TS])
MOVED = TWO + np.array([0, 0, 0.3])
assert np.allclose(ONE[40], 0) and np.allclose(TWO[40], 0)
assert min(np.linalg.norm(ONE - p, axis=1).min() for p in MOVED) > 0.15


def clip(q, side):
    """The part of the polygon q where the function side is at least 0, with linear interpolation."""
    out = []
    for p, r in zip(q, np.roll(q, -1, axis=0)):
        s, t = side(p), side(r)
        if s >= 0:
            out.append(p)
        if s * t < 0:
            out.append(p + s / (s - t) * (r - p))
    return np.array(out)


ALT = ("Two panels. On the left, two curved sheets pass through each other, and the points that they share form a dark curve. "
       "On the right, two arcs in space meet at a marked point, and a dashed copy of one arc passes the other arc without "
       "meeting it.")


@figure("g9-trnv-double-point", size=(FULL * 0.95, 2.3), panels=2, share=False, alt=ALT)
def double_point(a, b):
    a.camera = cam = Camera(-52, 26)
    light = cam.eye + 0.9 * cam.up - 0.4 * cam.right
    light /= np.linalg.norm(light)
    # The side of a sheet on which the eye is: the parts of the other sheet on this side are drawn last.
    above = lambda p: p[2] - flat(p[0], p[1])[2]
    right = lambda p: (p[0] - upright(p[1], p[2])[0]) * np.sign(cam.eye[0] + 0.25 * cam.eye[2])
    items = []
    us = np.linspace(-1, 1, 17)
    for f, side, colour, vs in ((flat, right, "series1", us), (upright, above, "series2", np.linspace(-0.8, 0.8, 15))):
        for u0, u1 in zip(us[:-1], us[1:]):
            for v0, v1 in zip(vs[:-1], vs[1:]):
                q = np.array([f(u0, v0), f(u1, v0), f(u1, v1), f(u0, v1)])
                n = np.cross(q[2] - q[0], q[3] - q[1])
                s = abs(n @ light) / np.linalg.norm(n)
                for sign in (-1, 1):
                    part = clip(q, lambda p, side=side, sign=sign: sign * side(p))
                    if len(part) > 2:
                        items.append((sign, cam.depth(q.mean(axis=0)), part, tint(colour, 0.88 - 0.4 * s)))
    for _, _, q, fill in sorted(items, key=lambda it: it[:2]):
        a.path(q, color=fill, width=0.2, closed=True, fill=fill, opacity=0.88)
    a.path(LINE, color="ink", width=1.6)
    # From this side the two arcs cross in the drawing at the origin only.
    b.camera = Camera(48, 24)
    b.path(TWO, color="series2", width=1.5)
    b.path(ONE, color="series1", width=1.5)
    b.path(MOVED, color="white", width=4.5)
    b.path(MOVED, color="series2", width=1.3, dash="dashed")
    b.point((0, 0, 0), color="ink", r=2.0)
