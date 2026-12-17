"""G2, Chapter 3, fig:isp-screw.

A screw motion: a turn by 2pi/3 about the z axis followed by the translation by 1.2 along it. Each point moves
along a helix about the axis.

The method: the motion is x -> Ax + b with A the turn by 2pi/3 about e3 and b = (0, 0, 1.2). The program checks
that A fixes e3, that b lies on the axis, and that the image of each vertex is the end of its helix.
"""

import math

import numpy as np

from mhb.figlib import figure

TH, H = 2 * math.pi / 3, 1.2
A = np.array([[math.cos(TH), -math.sin(TH), 0], [math.sin(TH), math.cos(TH), 0], [0, 0, 1]])
B = np.array([0, 0, H])
assert np.allclose(A @ [0, 0, 1], [0, 0, 1]) and np.allclose(A @ A.T, np.eye(3))
TRI = np.array([[1.0, 0, 0], [1.35, 0.45, 0], [0.75, 0.35, 0]])
IMG = TRI @ A.T + B


def helix(p, n=60):
    r, a0 = math.hypot(p[0], p[1]), math.atan2(p[1], p[0])
    return [(r * math.cos(a0 + t * TH), r * math.sin(a0 + t * TH), p[2] + t * H) for t in np.linspace(0, 1, n)]


for p, q in zip(TRI, IMG):
    assert np.allclose(helix(p)[-1], q)

ALT = ("A vertical axis, a small triangle near the bottom and its image higher up and turned by a third of a turn "
       "about the axis. A dashed helix joins a vertex to its image.")


@figure("g2-isp-screw", size=(2.6, 2.4), view=(-75, 28), alt=ALT)
def screw(c):
    c.segment3((0, 0, -0.3), (0, 0, 1.75), color="muted", width=0.6)
    c.label((0, 0, 1.75), r"\ell", pos="above")
    c.polygon3(TRI, fill="series3", k=0.6, opacity=0.9, edge="ink")
    c.polygon3(IMG, fill="series1", k=0.6, opacity=0.9, edge="ink")
    c.path(helix(TRI[0]), color="series3", width=0.8, dash="dashed")
    c.point(TRI[0], r"x", pos="below")
    c.point(IMG[0], r"Ax+b", pos="above")
    c.arrow3((0, 0, 0), (0, 0, H), color="series1", width=0.9, label=r"b", pos="right")
