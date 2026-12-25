"""G9, Chapter 5, fig:tubn-opening. The two strips around a closed curve.

The strip {(t, v)} is the set of the points c(t) + v e(t) with c(t) = (cos t, sin t, 0). In (a) e(t) = (0, 0, 1). In (b)
e(t) = cos(t/2) (cos t, sin t, 0) + sin(t/2) (0, 0, 1), which comes back as -e after one turn. The program checks both
facts and that the edge of (b) closes after two turns only.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint

TAU, H = 2 * math.pi, 0.36


def annulus(t, v):
    return np.array([math.cos(t), math.sin(t), v])


def moebius(t, v):
    r = 1 + v * math.cos(t / 2)
    return np.array([r * math.cos(t), r * math.sin(t), v * math.sin(t / 2)])


assert np.allclose(annulus(TAU, H), annulus(0, H))
assert np.allclose(moebius(TAU, H), moebius(0, -H)) and np.allclose(moebius(2 * TAU, H), moebius(0, H))

ALT = ("Two panels. On the left, a closed band like a short pipe, with a closed curve around its middle and two separate "
       "edges. On the right, a band with a half turn, with a closed curve along its middle. Its edge is one long curve that "
       "goes round twice.")


def draw(ax, f):
    ax.camera = cam = Camera(-70, 28)
    light = cam.eye + 0.8 * cam.up - 0.5 * cam.right
    light /= np.linalg.norm(light)
    ts, vs = np.linspace(0, TAU, 73), np.linspace(-H, H, 5)
    items = []
    for t0, t1 in zip(ts[:-1], ts[1:]):
        for v0, v1 in zip(vs[:-1], vs[1:]):
            q = np.array([f(t0, v0), f(t1, v0), f(t1, v1), f(t0, v1)])
            n = np.cross(q[2] - q[0], q[3] - q[1])
            shade = tint("series2", 0.86 - 0.34 * abs(float(n @ light)) / np.linalg.norm(n))
            items.append((cam.depth(q.mean(axis=0)), q, shade, None))
        for v, colour, width in ((0.0, "series1", 1.5), (-H, "ink", 0.9), (H, "ink", 0.9)):
            q = np.array([f(t0, v), f(t1, v)])
            items.append((cam.depth(q.mean(axis=0)) + 0.12, q, colour, width))
    for _, q, colour, width in sorted(items, key=lambda it: it[0]):
        if width is None:
            ax.path(q, color=colour, width=0.2, closed=True, fill=colour)
        else:
            ax.path(q, color=colour, width=width)


@figure("g9-tubn-opening", size=(FULL * 0.85, 1.7), panels=2, alt=ALT)
def opening(a, b):
    draw(a, annulus)
    draw(b, moebius)
