"""G3, Chapter 4, fig:ffm-cylinder-unroll.

Left: the strip 0 <= u <= 2 pi, -1 <= v <= 1.2 of the plane with the triangle (1, -0.6), (2.6, -0.4), (1.6, 0.7)
and the line v = -0.9 + 0.3 u. Right: their images on the cylinder under phi(u, v) = (cos u, sin u, v), the local
isometry of sec:ffm-isometries. The line becomes one turn of a helix.

The method: the cylinder is drawn as shaded faces in the order of depth. The program checks that each side of the
triangle and the line keep their lengths on the cylinder, and that the angles of the triangle keep their sizes.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure

TRI = np.array([(1.0, -0.6), (2.6, -0.4), (1.6, 0.7)])
LINE = np.array([(u, -0.9 + 0.3 * u) for u in np.linspace(0, 2 * math.pi, 721)])


def phi(u, v):
    return np.array([math.cos(u), math.sin(u), v])


def seg(p, q, n=200):
    return np.array([p + t * (q - p) for t in np.linspace(0, 1, n + 1)])


def length(pts):
    return float(np.linalg.norm(np.diff(pts, axis=0), axis=1).sum())


def image(pts):
    return np.array([phi(*p) for p in pts])


SIDES = [seg(TRI[k], TRI[(k + 1) % 3]) for k in range(3)]
for sd in SIDES:
    assert abs(length(image(sd)) - length(sd)) < 1e-4
assert abs(length(image(LINE)) - length(LINE)) < 1e-4


def dphi(p, d):
    return np.array([-math.sin(p[0]) * d[0], math.cos(p[0]) * d[0], d[1]])


for k in range(3):
    p, d1, d2 = TRI[k], TRI[(k + 1) % 3] - TRI[k], TRI[k - 1] - TRI[k]
    w1, w2 = dphi(p, d1), dphi(p, d2)
    c3 = w1 @ w2 / (np.linalg.norm(w1) * np.linalg.norm(w2))
    c2 = d1 @ d2 / (np.linalg.norm(d1) * np.linalg.norm(d2))
    assert abs(c3 - c2) < 1e-12


def fan(s, t):
    """The triangle as the image of the square, with the side s = 0 collapsed to the first vertex."""
    return TRI[0] + s * ((1 - t) * (TRI[1] - TRI[0]) + t * (TRI[2] - TRI[0]))


VIEW = (100, 18)
ALT = ("Two panels. Left: a long horizontal strip of the plane with a shaded triangle and a slanted straight line "
       "across the whole strip. Right: the strip rolled into a vertical cylinder; the triangle lies on the cylinder "
       "with curved sides, and the line has become a helix that goes once around.")


@figure("g3-ffm-cylinder-unroll", size=(FULL, 2.3), panels=2, ratios=(1.4, 0.6), share=False, view=VIEW, alt=ALT)
def unroll(a, b):
    a.polygon([(0, -1), (2 * math.pi, -1), (2 * math.pi, 1.2), (0, 1.2)], fill="accent", color="muted", width=0.4,
              opacity=0.25)
    a.polygon(TRI, fill="accent", color="ink", width=0.7)
    a.path(LINE, color="ink", width=0.8)
    a.label((0, -1), "0", pos="below", size="footnotesize")
    a.label((2 * math.pi, -1), r"2\pi", pos="below", size="footnotesize")
    s = Scene(b)
    s.surface(grid(phi, 0, 2 * math.pi, -1, 1.2, 48, 8), color="accent", edge="light", width=0.05, k=(0.2, 0.7),
              opacity=0.9)
    n0 = len(s.items)
    s.surface(grid(lambda u, v: phi(*fan(u, v)), 0, 1, 0, 1, 6, 6), color="accent", edge="accent", width=0.05,
              k=(0.1, 0.4))
    s.items[n0:] = [(d + 5, kd, dat) for d, kd, dat in s.items[n0:]]          # the triangle faces the eye
    for sd in SIDES:
        s.curve(image(sd[::10]), color="ink", width=0.7, bias=6)
    H = image(LINE[::4])
    for p, q in zip(H[:-1], H[1:]):
        s.curve([p, q], color="ink", width=0.8, bias=6 if s.depth((p + q) / 2) > 0 else 0.05)
    s.draw()
