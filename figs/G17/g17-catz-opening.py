"""G17, Chapter 9, fig:catz-opening.

Triangles with equal sides in a tree, in the disc model of the hyperbolic plane and on the unit sphere, each above the
triangle in the plane with the same sides. The program computes the distance from a corner to the midpoint of the
opposite side in each of the six triangles.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

TURN = [math.radians(t) for t in (90, 210, 330)]
UP = 1.45           # the height of the centre of the upper pictures
LOW = -1.35         # the same for the plane triangles


# the disc
def shift(z, v):
    return (v + z) / (1 + z.conjugate() * v)


def dist(z, w):
    return 2 * math.atanh(abs((w - z) / (1 - z.conjugate() * w)))


def geodesic(z, w, n=40):
    u = (w - z) / (1 - z.conjugate() * w)
    r = math.atanh(abs(u))
    return [shift(z, math.tanh(r * i / n) * u / abs(u)) for i in range(n + 1)]


DISC = [math.tanh(0.75) * cmath.exp(1j * t) for t in TURN]
SIDE = dist(DISC[0], DISC[1])
MID = geodesic(DISC[1], DISC[2])[20]
MEDIAN = dist(DISC[0], MID)
assert all(math.isclose(dist(DISC[i], DISC[j]), SIDE) for i, j in ((1, 2), (0, 2)))
assert MEDIAN < SIDE * math.sqrt(3) / 2

# the sphere: the north pole and two points of the equator
CAM = Camera(45, 24)


def arc(u, v, n=40):
    t = math.acos(float(np.dot(u, v)))
    return [(math.sin((1 - i / n) * t) * u + math.sin(i / n * t) * v) / math.sin(t) for i in range(n + 1)]


P, X, Y = np.array([0.0, 0, 1]), np.array([1.0, 0, 0]), np.array([0.0, 1, 0])
M = (X + Y) / math.sqrt(2)
assert math.isclose(math.acos(float(P @ M)), math.pi / 2)
# (side, median above, median below) of the tree, the disc and the sphere
VALUES = [(2.0, 1.0, math.sqrt(3)), (SIDE, MEDIAN, SIDE * math.sqrt(3) / 2),
          (math.pi / 2, math.pi / 2, math.pi / 2 * math.sqrt(3) / 2)]
assert [f"{v:.3f}" for v in VALUES[0][1:] + VALUES[2][1:]] == ["1.000", "1.732", "1.571", "1.360"]
ALT = ("Three triangles with equal sides in the upper row, and three plane triangles with equal sides below them. The "
       "coloured line from the corner p to the midpoint m has the length 1 in a tree and 1.732 below it. In the disc "
       f"model of the hyperbolic plane the lengths are {MEDIAN:.3f} and {VALUES[1][2]:.3f}. On a sphere they are "
       "1.571 and 1.360.")


def xy(pts, up=UP, k=1.0):
    return [(k * z.real, k * z.imag + up) for z in pts]


@figure("g17-catz-opening", size=(FULL, 3.1), panels=3, share=True, alt=ALT)
def opening(a, b, c):
    for panel, (_, top, low) in zip((a, b, c), VALUES):
        panel.view(-1.4, 1.4, -2.35, 2.75)
        tri = [1.12 * cmath.exp(1j * t) for t in TURN]
        m = (tri[1] + tri[2]) / 2
        panel.path(xy(tri, LOW), color="ink", width=1.1, closed=True)
        panel.path(xy([tri[0], m], LOW), color="accent", width=1.8)
        for z, name, pos in ((tri[0], "p", "above"), (tri[1], "x", "below"), (tri[2], "y", "below"), (m, "m", "below")):
            panel.point((z.real, z.imag + LOW), name, pos=pos, r=1.7)
        panel.label((0, LOW - 0.25), f"{low:.3f}", pos="right", color="accent", size="footnotesize")
    # the tree
    legs = [1.1 * cmath.exp(1j * t) for t in TURN]
    for z in legs[1:]:
        a.path(xy([0j, z]), color="ink", width=1.1)
    a.path(xy([legs[0], 0j]), color="accent", width=1.8)
    for z, name, pos in ((legs[0], "p", "above"), (legs[1], "x", "below"), (legs[2], "y", "below"), (0j, "m", "below")):
        a.point((z.real, z.imag + UP), name, pos=pos, r=1.7)
    a.label((0, UP + 0.55), "1", pos="right", color="accent", size="footnotesize")
    # the disc, drawn with the radius 1.12
    k = 1.12
    b.circle((0, UP), k, color="muted", width=0.6)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        b.path(xy(geodesic(DISC[i], DISC[j]), k=k), color="ink", width=1.1)
    b.path(xy(geodesic(DISC[0], MID), k=k), color="accent", width=1.8)
    for z, name, pos in ((DISC[0], "p", "above"), (DISC[1], "x", "below"), (DISC[2], "y", "below"), (MID, "m", "below")):
        b.point((k * z.real, k * z.imag + UP), name, pos=pos, r=1.7)
    b.label((0, k * MID.imag + UP - 0.32), f"{MEDIAN:.3f}", pos="below", color="accent", size="footnotesize")
    # the sphere
    def flat(pts):
        return [(k * q[0], k * q[1] + UP) for q in (CAM.project(p) for p in pts)]
    c.circle((0, UP), k, color="muted", width=0.6)
    around = [np.array([math.cos(t), math.sin(t), 0.0]) for t in np.linspace(math.radians(-45), math.radians(135), 61)]
    c.path(flat(around), color="muted", width=0.6)
    for u, v in ((P, X), (P, Y), (X, Y)):
        c.path(flat(arc(u, v)), color="ink", width=1.1)
    c.path(flat(arc(P, M)), color="accent", width=1.8)
    for q, name, pos in ((P, "p", "above"), (X, "x", "below"), (Y, "y", "below"), (M, "m", "below")):
        c.point(flat([q])[0], name, pos=pos, r=1.7)
    q = flat([M])[0]
    c.label((q[0], q[1] - 0.32), "1.571", pos="below", color="accent", size="footnotesize")
    a.caption = "a tree"
    b.caption = "the disc model"
    c.caption = "the unit sphere"
