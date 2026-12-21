"""G3, Chapter 3, fig:rsf-stereographic.

The unit sphere above and below the plane z = 0, the north pole n, and two points of the sphere: p1 in the southern
hemisphere and p2 in the northern one. The line from n through each point meets the plane in its image (for p1 the line runs on to p1) under the
stereographic projection pi_n(x, y, z) = (x, y) / (1 - z), inside the unit circle for p1 and outside for p2.

The method: the plane and the sphere are drawn as small shaded faces in the order of depth. The program checks that
each image is on the line from n through the point, and that the inverse chart of eq:rsf-stereo-inverse returns
the point.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import figure

N = np.array([0.0, 0.0, 1.0])


def sphere(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def proj(p):
    return np.array([p[0] / (1 - p[2]), p[1] / (1 - p[2]), 0.0])


def chart(u, v):
    d = u * u + v * v + 1
    return np.array([2 * u, 2 * v, u * u + v * v - 1]) / d


P1 = sphere(math.radians(-20), math.radians(-40))
P2 = sphere(math.radians(-115), math.radians(25))
for p in (P1, P2):
    q = proj(p)
    t = 1 / (1 - p[2])
    assert np.allclose(N + t * (p - N), q)
    assert np.allclose(chart(q[0], q[1]), p)
assert np.linalg.norm(proj(P1)) < 1 < np.linalg.norm(proj(P2))
W = 2.6
ALT = ("A sphere cut by a horizontal plane through its centre, with the equator drawn on the plane. Two straight lines "
       "start at the north pole. One passes through a point of the lower half of the sphere and meets the plane "
       "inside the equator; the other passes through a point of the upper half and meets the plane outside it.")


@figure("g3-rsf-stereographic", size=(3.6, 2.6), view=(-60, 18), alt=ALT)
def stereo(ax):
    s = Scene(ax)
    plane = grid(lambda u, v: np.array([u, v, 0.0]), -W, W, -W, W, 16, 16)
    s.surface(plane, color="muted", edge="light", width=0.05, k=(0.8, 0.9), opacity=0.6)
    S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
    s.surface(S, color="accent", edge="accent", width=0.05, k=(0.45, 0.85), opacity=0.45)
    s.curve([sphere(t, 0) for t in np.linspace(0, 2 * math.pi, 73)], color="ink", width=0.6)
    for p in (P1, P2):
        q = proj(p)
        end = max(1.0, 1 - p[2])                 # the line runs on to p when p is below the plane
        s.curve([N + t * (q - N) for t in np.linspace(0, end, 40)], color="ink", width=0.7, bias=0.6)
        s.dot(p, r=0.045, bias=0.6)
        s.dot(q, r=0.045, bias=0.6)
    s.dot(N, r=0.045, bias=0.6)
    s.draw()
    ax.label(N, r"\mathbf{n}", pos="above")
    ax.label(P1, r"\mathbf{p}_1", pos="right")
    ax.label(proj(P1), r"\pi_{\mathbf{n}}(\mathbf{p}_1)", pos="left")
    ax.label(P2, r"\mathbf{p}_2", pos="above", halo=True)
    ax.label(proj(P2), r"\pi_{\mathbf{n}}(\mathbf{p}_2)", pos="below")
