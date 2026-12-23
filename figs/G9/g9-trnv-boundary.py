"""G9, Chapter 2, fig:trnv-boundary. The half sphere z >= 0 and two planes.

(a) The plane x = 1/2 cuts the half sphere in the half circle y^2 + z^2 = 3/4, z >= 0. (b) The plane x + z = 1 cuts it in
the circle with the centre (1/2, 0, 1/2) and the radius 1/sqrt 2, which touches the edge at (1, 0, 0). The part of
the half sphere behind the plane is drawn first, then the plane, then the part in front of it. The program checks that both curves lie on the sphere and on
their plane, that the circle has z >= 0 with equality at (1, 0, 0) only, and that its tangent there is the tangent of
the edge.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint

HALF = np.array([[0.5, math.sqrt(0.75) * math.cos(t), math.sqrt(0.75) * math.sin(t)]
                 for t in np.linspace(0, math.pi, 61)])
E1, E2 = np.array([0.0, 1.0, 0.0]), np.array([1.0, 0.0, -1.0]) / math.sqrt(2)
RING = np.array([np.array([0.5, 0, 0.5]) + (math.sin(t) * E1 + math.cos(t) * E2) / math.sqrt(2)
                 for t in np.linspace(0, 2 * math.pi, 97)])
for curve, normal, level in ((HALF, (1, 0, 0), 0.5), (RING, (1, 0, 1), 1.0)):
    assert np.allclose(np.linalg.norm(curve, axis=1), 1) and np.allclose(curve @ np.array(normal), level)
assert abs(HALF[0][2]) < 1e-12 and abs(HALF[-1][2]) < 1e-12
assert np.allclose(RING[0], (1, 0, 0)) and RING[1:-1, 2].min() > 0
STEP = RING[1] - RING[-2]
assert np.allclose(STEP / np.linalg.norm(STEP), (0, 1, 0), atol=1e-6)

ALT = ("Two panels, each with a half sphere standing on its open edge and a plane through it. On the left, the plane is "
       "upright and cuts the half sphere in an arc with two marked ends on the edge. On the right, the plane leans, and it "
       "cuts the half sphere in a whole circle that touches the edge at one marked point.")


def quad(f, us, vs):
    return [np.array([f(u0, v0), f(u1, v0), f(u1, v1), f(u0, v1)])
            for u0, u1 in zip(us[:-1], us[1:]) for v0, v1 in zip(vs[:-1], vs[1:])]


def ball(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def clip(q, side):
    """The part of the polygon q where the affine function side is at least 0."""
    out = []
    for p, r in zip(q, np.roll(q, -1, axis=0)):
        s, t = side(p), side(r)
        if s >= 0:
            out.append(p)
        if s * t < 0:
            out.append(p + s / (s - t) * (r - p))
    return np.array(out)


def draw(ax, centre, a, b, ra, rb, curve, dots):
    ax.camera = cam = Camera(-38, 24)
    light = cam.eye + 0.8 * cam.up - 0.5 * cam.right
    light /= np.linalg.norm(light)
    normal = np.cross(a, b)
    normal *= np.sign(normal @ cam.eye)
    frame = [centre + u * ra * a + v * rb * b for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    faces = quad(ball, np.linspace(0, 2 * math.pi, 41), np.linspace(0, math.pi / 2, 11))
    faces.sort(key=lambda q: cam.depth(q.mean(axis=0)))
    for sign in (-1, 1):
        for q in faces:
            n = q.mean(axis=0)
            s = abs(n @ light) / np.linalg.norm(n)
            part = clip(q, lambda p, sign=sign: sign * (normal @ (p - centre)))
            if len(part) > 2:
                ax.path(part, color=None, closed=True, fill=tint("series1", 0.86 - 0.34 * s), opacity=0.6)
        if sign < 0:
            ax.path(frame, color="series2", width=0.5, closed=True, fill=tint("series2", 0.72), opacity=0.6)
    ax.path([ball(t, 0) for t in np.linspace(0, 2 * math.pi, 97)], color="series1", width=1.3)
    ax.path(curve, color="ink", width=1.5)
    for p in dots:
        ax.point(p, color="ink", r=2.0)


@figure("g9-trnv-boundary", size=(FULL * 0.95, 2.35), panels=2, alt=ALT)
def boundary(a, b):
    draw(a, np.array([0.5, 0, 0.45]), E1, np.array([0, 0, 1.0]), 1.2, 0.75, HALF, [HALF[0], HALF[-1]])
    draw(b, np.array([0.5, 0, 0.5]), E1, E2, 1.1, 1.0, RING, [RING[0]])
