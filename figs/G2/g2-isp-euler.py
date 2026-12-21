"""G2, Chapter 3, fig:isp-euler.

A rotation A of space about the axis R u. The plane through 0 perpendicular to u turns in itself by the angle theta,
and a point x moves on a circle about the axis to A x.

The method: A is the rotation by theta about u = e3 (Rodrigues). The program checks that A u = u, that A keeps
the plane u-perp and turns its vectors by theta, and that A x stays at the same height x . u and at the same distance
from the axis, so x and A x lie on one circle about the axis.
"""

import math

import numpy as np

from mhb.figlib import figure
from solidkit import rotation

TH = math.radians(75)
U = np.array([0.0, 0.0, 1.0])
A = rotation(U, TH)
X = np.array([1.0, -0.25, 0.75])
AX = A @ X
C = (X @ U) * U                                  # the centre of the circle of x, on the axis
E = np.array([1.0, 0.0, 0.0])                    # a vector of the plane u-perp

assert np.allclose(A @ U, U)
assert abs(A @ E @ U) < 1e-12 and abs(math.acos(E @ (A @ E)) - TH) < 1e-12
assert abs(AX @ U - X @ U) < 1e-12
assert abs(np.linalg.norm(AX - C) - np.linalg.norm(X - C)) < 1e-12

ALT = ("A vertical axis through the origin along the unit vector u, and a horizontal square patch of the plane "
       "perpendicular to u. In the plane a vector turns by the angle theta. Above the plane a dashed circle about the "
       "axis carries a point x along an arc to the point Ax.")


def circ(centre, r, a0, a1, n=120):
    t = np.linspace(a0, a1, n)
    return centre + r * np.stack([np.cos(t), np.sin(t), 0 * t], axis=1)


@figure("g2-isp-euler", size=(2.9, 2.6), view=(-58, 20), alt=ALT)
def euler(c):
    S = 1.35
    c.polygon3([(-S, -S, 0), (S, -S, 0), (S, S, 0), (-S, S, 0)], fill="series3", k=0.85, opacity=0.6, edge="muted",
               width=0.4)
    c.segment3((0, 0, -0.9), (0, 0, 0), color="muted", width=0.6, dash="dashed")
    c.segment3((0, 0, 0), (0, 0, 1.55), color="ink", width=0.8)
    c.arrow3((0, 0, 0), 0.6 * U, color="ink", width=1.0)
    # The far edge of the plane runs through the label of u, so the label gets a halo.
    c.label(0.6 * U, r"\mathbf{u}", pos="left", halo=True)
    c.label((0, 0, 1.55), r"\mathbb{R}\mathbf{u}", pos="above")
    # the plane turns by theta
    c.arrow3((0, 0, 0), E, color="series1", width=0.8)
    c.arrow3((0, 0, 0), A @ E, color="series1", width=0.8)
    c.path(circ(np.zeros(3), 0.45, 0, TH), color="series1", width=0.6)
    c.label(circ(np.zeros(3), 0.6, TH / 2, TH / 2, 1)[0], r"\theta", pos="center", color="series1")
    # the circle of x
    r = np.linalg.norm(X - C)
    a0 = math.atan2(X[1], X[0])
    c.path(circ(C, r, 0, 2 * math.pi, 180), color="muted", width=0.4, dash="dashed", closed=True)
    c.path(circ(C, r, a0, a0 + TH, 60), color="series2", width=1.0, arrow="->")
    c.segment3(C, X, color="muted", width=0.4)
    c.segment3(C, AX, color="muted", width=0.4)
    c.point(X, "x", pos="below")
    c.point(AX, "Ax", pos="right", halo=True)
