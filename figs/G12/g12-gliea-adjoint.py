"""G12, Chapter 1, fig:gliea-adjoint.

(a) A vector w and a circle on which the turns about w move points. (b) The same picture after the rotation R by 70
degrees about the vertical axis: the vector R w, and its circle.

The program checks R (hat w) R^(-1) = hat(R w), and that R e^(t hat w) R^(-1) moves the points of the second circle on
that circle.
"""

import math

import numpy as np

from g12glieakit import rot
from mhb.figlib import FULL, figure

TURN = math.radians(70)
R = rot((0, 0, 1), TURN)


def direction(tilt, azimuth):
    t, a = math.radians(tilt), math.radians(azimuth)
    return np.array([math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t)])


def hat(w):
    return np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]])


W = 1.5 * direction(60, 70)
RW = R @ W
assert np.allclose(R @ hat(W) @ R.T, hat(RW))


def ring(w, n=72, r=0.38):
    """The circle of radius r around the vector w, with its center at 0.62 w, in the direction of the turns about w."""
    u = w / np.linalg.norm(w)
    a = np.cross((0, 0, 1), u)
    a /= np.linalg.norm(a)
    b = np.cross(u, a)
    return np.array([0.62 * w + r * (math.cos(t) * a + math.sin(t) * b) for t in np.linspace(0, 2 * math.pi, n + 1)])


C1, C2 = ring(W), ring(RW)
assert np.allclose([R @ p for p in C1], C2)
for k in (5, 20, 50):
    g = R @ rot(W, 2 * math.pi * k / 72) @ R.T
    assert np.allclose(g @ C2[0], C2[k])
ALT = ("Two pictures in space with a vertical axis. On the left a vector w leans to the right, with a circle around it. "
       "On the right the vector and its circle are turned about the vertical axis and lean to the left. An arc with an "
       "arrow on the horizontal circle shows the turn.")


def scene(ax, w, c, name, pos):
    ax.path([(0, 0, 0), (0, 0, 1.45)], color="muted", width=0.5, arrow="->")
    ax.path([0.9 * direction(90, t) for t in np.linspace(0, 360, 73)], color="muted", width=0.4)
    ax.path([(0, 0, 0), 0.62 * w], color="accent", width=1.4)
    ax.path(c, color="ink", width=0.9)
    for k in (9, 45):
        ax.path([c[k], c[k + 3]], color="ink", width=0.9, arrow="->")
    ax.arrow(0.62 * w, w, color="accent", width=1.4)
    ax.label(w, name, pos=pos, color="accent", gap=4)
    foot = [w[0], w[1], 0]
    ax.path([(0, 0, 0), foot], color="muted", width=0.5, dash="dashed")
    ax.path([foot, w], color="muted", width=0.5, dash="dashed")
    ax.point((0, 0, 0), r=1.4)


@figure("g12-gliea-adjoint", size=(FULL, 2.3), panels=2, view=(-75, 28), alt=ALT)
def adjoint(a, b):
    scene(a, W, C1, r"\mathbf{w}", "above")
    scene(b, RW, C2, r"R\mathbf{w}", "above")
    h = np.array([W[0], W[1], 0]) / math.hypot(W[0], W[1])
    b.path([(0, 0, 0), 0.9 * h], color="muted", width=0.5, dash="dashed")
    b.path([0.9 * rot((0, 0, 1), s * TURN) @ h for s in np.linspace(0, 1, 30)], color="ink", width=1.0, arrow="->")
    b.label(0.9 * rot((0, 0, 1), TURN / 4) @ h, r"70^\circ", pos="above right", gap=3)
