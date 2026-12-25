"""G9, Chapter 7, fig:hndl-framing. The framings 0, 1 and 2 of the trivial knot.

K is the unit circle of the plane z = 0, and K' is the curve at the distance 0.22 whose direction turns m times around K. The
band consists of the segments from K to K'. The program checks lk(K, K') = m with the integral of Gauss.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint

TAU, W, N = 2 * math.pi, 0.22, 240
CAM = Camera(-90, 66)


def knot(t):
    t = np.asarray(t, float)
    return np.stack([np.cos(t), np.sin(t), 0 * t], axis=-1)


def parallel(t, m, w=W):
    """The point of the band at the distance w from K(t). The angle starts at the outer side, at the front of the circle."""
    t = np.asarray(t, float)
    x = -m * (t + math.pi / 2)
    out = np.cos(x)[..., None] * knot(t) + np.sin(x)[..., None] * np.array([0, 0, 1.0])
    return knot(t) + w * out


def gauss(k, c):
    dk = (np.roll(k, -1, axis=0) - np.roll(k, 1, axis=0)) / 2
    dc = (np.roll(c, -1, axis=0) - np.roll(c, 1, axis=0)) / 2
    d = k[:, None, :] - c[None, :, :]
    num = np.einsum("ijk,ijk->ij", d, np.cross(dk[:, None, :], dc[None, :, :]))
    return (num / np.linalg.norm(d, axis=2) ** 3).sum() / (4 * math.pi)


S = TAU * np.arange(600) / 600
for m in (0, 1, 2):
    assert np.allclose(gauss(knot(S), parallel(S, m)), m, atol=1e-3)

ALT = ("Three rings, each with a round knot K, a second knot K' beside it, and a band between them. In the first the band is flat. "
       "In the second it makes one full turn, and in the third two full turns.")


def visible(p, quads):
    """True if no patch of the band hides the point p from the eye."""
    m = np.stack([CAM.right, CAM.up, CAM.eye])
    x, y, z = m @ p
    for q in quads:
        a, b, c, d = q @ m.T
        for u, v, w in ((a, b, c), (a, c, d)):
            t = np.array([v - u, w - u])[:, :2].T
            if abs(np.linalg.det(t)) < 1e-9:
                continue
            s = np.linalg.solve(t, np.array([x, y]) - u[:2])
            if s.min() >= 0 and s.sum() <= 1 and u[2] + s @ np.array([v[2] - u[2], w[2] - u[2]]) > z + 0.03:
                return False
    return True


def draw(ax, m):
    ax.camera = CAM
    ts = np.linspace(0, TAU, N + 1)
    quads = [np.array([knot(t0), knot(t1), parallel(t1, m), parallel(t0, m)]) for t0, t1 in zip(ts[:-1], ts[1:])]
    for q in sorted(quads, key=lambda q: CAM.depth(q.mean(axis=0))):
        n = np.cross(q[1] - q[0], q[3] - q[0])
        c = tint("series1", 0.80) if n @ CAM.eye < 0 else tint("series1", 0.55)
        ax.path(q, color=c, width=0.3, closed=True, fill=c)
    for curve, colour, width in ((knot(ts), "ink", 1.5), (np.array([parallel(t, m) for t in ts]), "series2", 1.4)):
        run = []
        for p, ok in [(p, visible(p, quads)) for p in curve] + [(None, False)]:
            if ok:
                run.append(p)
            elif run:
                ax.path(run, color=colour, width=width)
                run = []
    ax.label(knot(0.75 * math.pi) * 0.93, "K", pos="below right", gap=3)
    ax.label(parallel(-0.32 * math.pi, m), "K'", pos="below right", color="series2", gap=3)
    ax.label((0, 0, 0), str(m), pos="center", size="normalsize")


@figure("g9-hndl-framing", size=(FULL, 1.6), panels=3, share=True, alt=ALT)
def framing(a, b, c):
    for ax, m in ((a, 0), (b, 1), (c, 2)):
        draw(ax, m)
