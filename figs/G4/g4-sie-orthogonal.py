"""G4, Chapter 3, fig:sie-orthogonal.

Two panels. (a) The orthogonal group O(2) seen through the map A -> (a11, a21, det A) to R^3. The rotations
[[cos t, -sin t], [sin t, cos t]] go to the circle (cos t, sin t, 1) and the reflections
[[cos t, sin t], [sin t, -cos t]] to the circle (cos t, sin t, -1). The map is one to one on O(2), so O(2) is two
circles, a manifold of dimension 1 = 2 (2 - 1) / 2. The tangent vector at the identity, the skew matrix
[[0, -1], [1, 0]], goes to the vector (0, 1, 0). (b) The columns of a matrix of O(2): the first column a1 is a unit
vector, and the second column is one of the two unit vectors orthogonal to it.

The program checks that each sampled matrix satisfies A^T A = I with the right determinant, and that the derivative
of t -> rotation(t) at t = 0 is skew.
"""

import math

import numpy as np

from g4kit import Scene
from mhb.figlib import FULL, figure


def rot(t):
    return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])


def ref(t):
    return np.array([[math.cos(t), math.sin(t)], [math.sin(t), -math.cos(t)]])


TS = np.linspace(0, 2 * math.pi, 145)
for t in TS:
    for A, d in ((rot(t), 1), (ref(t), -1)):
        assert np.allclose(A.T @ A, np.eye(2)) and abs(np.linalg.det(A) - d) < 1e-12
H = 1e-6
DB = (rot(H) - rot(-H)) / (2 * H)
assert np.allclose(DB + DB.T, 0, atol=1e-8) and np.allclose(DB, [[0, -1], [1, 0]], atol=1e-8)

TOP = [np.array([math.cos(t), math.sin(t), 1.0]) for t in TS]
BOT = [np.array([math.cos(t), math.sin(t), -1.0]) for t in TS]
T0 = 0.6
A1 = np.array([math.cos(T0), math.sin(T0)])
ALT = ("Two panels. On the left, two horizontal circles in space, one at height 1 marked SO(2) and one at height "
       "minus 1, with a dot for the identity on the upper circle and a tangent arrow there. On the right, a unit "
       "circle with a unit vector a1 and two opposite unit vectors orthogonal to it, the two choices of the second "
       "column.")


@figure("g4-sie-orthogonal", size=(FULL, 2.3), panels=2, view=(-60, 20), share=False, alt=ALT)
def orthogonal(a, b):
    s = Scene(a)
    s.curve([np.array([0, 0, -1.4]), np.array([0, 0, 1.5])], color="muted", width=0.4)
    s.curve(TOP, color="series1", width=1.2)
    s.curve(BOT, color="series2", width=1.2)
    s.arrow(np.array([1.0, 0, 1]), np.array([1.0, 0.7, 1]), color="series1", width=1.0)
    s.dot(np.array([1.0, 0, 1]), r=0.05)
    s.draw()
    a.label(np.array([1.0, 0, 1]), "I", pos="below", size="footnotesize")
    a.label(np.array([-0.7, -0.7, 1]), "SO(2)", pos="above left", color="series1", size="footnotesize")
    a.label(np.array([-0.7, -0.7, -1]), r"\det = -1", pos="below left", color="series2", size="footnotesize")
    b.circle((0, 0), 1.0, color="muted", width=0.5)
    b.arrow((0, 0), A1, color="ink", width=1.0, label=r"\mathbf{a}_1", pos="right")
    b.arrow((0, 0), (-A1[1], A1[0]), color="series1", width=1.0)
    b.arrow((0, 0), (A1[1], -A1[0]), color="series2", width=1.0)
    b.label((-A1[1], A1[0]), r"\det = 1", pos="above left", color="series1", size="footnotesize")
    b.label((A1[1], -A1[0]), r"\det = -1", pos="below right", color="series2", size="footnotesize")
    b.right_angle((0, 0), A1, (-A1[1], A1[0]))
