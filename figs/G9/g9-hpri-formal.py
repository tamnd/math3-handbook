"""G9, Chapter 11, fig:hpri-formal. A surface in space with two fields of planes along it.

The surface is the graph of 0.42 - 0.3 x^2 + 0.18 y^2 + 0.12 x. In (a) the small planes are the tangent planes. In (b) each plane
is turned by 55 degrees around its first direction. The program checks that both maps from the tangent planes to space are
injective, and that the planes of (b) are not tangent. It also checks that the camera sees the upper side of the surface
everywhere. So a point above the surface is never hidden, and the parts below are drawn before the surface.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint
from mhb.figlib.space import Camera

CAM = Camera(-58, 42)
R = 0.2                                                   # half the side of a small square
TURN = np.radians(55)


def f(x, y):
    return np.array([x, y, 0.42 - 0.3 * x * x + 0.18 * y * y + 0.12 * x])


def frame(x, y):
    """The derivatives in the directions x and y, made orthonormal, and the normal vector."""
    a, b = np.array([1, 0, 0.12 - 0.6 * x]), np.array([0, 1, 0.36 * y])
    a = a / np.linalg.norm(a)
    b = b - (a @ b) * a
    b = b / np.linalg.norm(b)
    return a, b, np.cross(a, b)


def planes(turn):
    for x in (-0.72, 0, 0.72):
        for y in (-0.72, 0, 0.72):
            a, b, n = frame(x, y)
            c = np.cos(turn) * b + np.sin(turn) * n
            assert np.allclose(np.linalg.norm(np.cross(a, c)), 1) and np.allclose(c @ n, np.sin(turn))
            yield f(x, y), a, c


def flat(p):
    """The picture of the points p, one in each row."""
    return np.asarray(p) @ np.stack([CAM.right, CAM.up], axis=1)


def halves(p, u, v):
    """The square p + a u + b v is cut along the surface: the part above it and the part below it."""
    a = np.linspace(-R, R, 13)
    low, high = np.full(13, -R), np.full(13, R)
    height = lambda b: (lambda q: q[2] - f(q[0], q[1])[2])(p[:, None] + u[:, None] * a + v[:, None] * b)
    assert np.all(height(low) < 0) and np.all(height(high) > 0)
    for _ in range(40):
        mid = (low + high) / 2
        up = height(mid) > 0
        low, high = np.where(up, low, mid), np.where(up, mid, high)
    cut = p + a[:, None] * u + low[:, None] * v
    return [np.vstack([cut, p + R * u + s * R * v, p - R * u + s * R * v]) for s in (1, -1)]


ALT = ("Two pictures of the same curved sheet with nine small squares on it. On the left, the squares lie flat on the sheet. On the right, "
       "each square is tilted and cuts through the sheet.")


@figure("g9-hpri-formal", size=(FULL, 2.0), panels=2, alt=ALT)
def formal(a, b):
    e = np.linspace(-1.05, 1.05, 31)
    for x in e:
        normal = np.array([0.6 * x - 0.12 + 0 * e, -0.36 * e, 1 + 0 * e])
        assert np.all(CAM.eye @ normal > 0)
    o = np.full(31, 1.05)
    rim = np.concatenate([f(e, -o).T, f(o, e).T, f(e[::-1], o).T, f(-o, e[::-1]).T])
    for ax, turn in ((a, 0), (b, TURN)):
        above, below = [], []
        for p, u, v in planes(turn):
            if turn:
                x, y = halves(p, u, v)
                above, below = above + [x], below + [y]
            else:
                above.append(np.array([p - R * u - R * v, p + R * u - R * v, p + R * u + R * v, p - R * u + R * v]))
        for q in below:
            ax.path(flat(q), closed=True, color="series2", fill=tint("series2", 0.6), width=0.6)
        ax.path(flat(rim), closed=True, color="series1", fill=tint("series1", 0.8), width=0.6)
        for c in np.linspace(-1.05, 1.05, 8)[1:-1]:
            ax.path(flat(f(e, 0 * e + c).T), color=tint("series1", 0.5), width=0.4)
            ax.path(flat(f(0 * e + c, e).T), color=tint("series1", 0.5), width=0.4)
        for q in above:
            ax.path(flat(q), closed=True, color="series2", fill=tint("series2", 0.45), width=0.6)
