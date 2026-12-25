"""G4, Chapter 7, fig:tlie-killing-sphere.

Three panels, one for each of the Killing fields L_x = (0, -z, y), L_y = (z, 0, -x) and L_z = (-y, x, 0) of the round
sphere S^2, the fields x -> e_i x x of the rotations about the three axes. Each panel draws arrows of the field
along three circles about its axis, which are integral curves, and dots at the two zeros, where the axis meets the
sphere.

The program checks that each field is tangent to S^2 at the arrows, that it is 0 exactly at +-e_i among the arrow
points and the zeros, that its derivative matrix is antisymmetric (so it is a Killing field of the Euclidean metric
and of the sphere), and that the brackets satisfy [L_x, L_y] = -L_z and its cyclic forms, with the bracket
[V, W] = DW V - DV W of fields on R^3.
"""

import math

import numpy as np

from g4kit import Scene, grid, sphere
from mhb.figlib import FULL, figure

E = np.eye(3)


def field(i):
    return lambda p: np.cross(E[i], p)


def jac(F, p, h=1e-6):
    return np.array([(F(p + h * e) - F(p - h * e)) / (2 * h) for e in E]).T


def bracket(V, W, p):
    return jac(W, p) @ V(p) - jac(V, p) @ W(p)


def frame(i):
    """Two unit vectors orthogonal to e_i."""
    return E[(i + 1) % 3], E[(i + 2) % 3]


def circles(i):
    a, b = frame(i)
    out = []
    for h in (-0.6, 0.0, 0.6):
        r = math.sqrt(1 - h * h)
        out.append([h * E[i] + r * (math.cos(t) * a + math.sin(t) * b) for t in np.linspace(0, 2 * math.pi, 13)[:-1]])
    return out


for i in range(3):
    F = field(i)
    for c in circles(i):
        for p in c:
            assert abs(p @ F(p)) < 1e-12 and np.linalg.norm(F(p)) > 0.7
    for s in (1, -1):
        assert np.linalg.norm(F(s * E[i])) == 0
    p = np.array([0.3, -0.5, 0.8])
    J = jac(F, p)
    assert np.linalg.norm(J + J.T) < 1e-9
for i in range(3):
    j, k = (i + 1) % 3, (i + 2) % 3
    for p in np.random.default_rng(3).normal(size=(20, 3)):
        assert np.linalg.norm(bracket(field(i), field(j), p) + field(k)(p)) < 1e-8
S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
NAMES = ("L_x", "L_y", "L_z")
ALT = ("Three spheres in a row. Each one carries arrows that run around three parallel circles, about an axis that "
       "is different for each sphere, with a dot at the point on the visible side where that axis meets the sphere.")


@figure("g4-tlie-killing-sphere", size=(FULL, 2.0), panels=3, view=(-55, 20), share=True, alt=ALT)
def killing_sphere(a, b, c):
    for i, ax in enumerate((a, b, c)):
        F = field(i)
        s = Scene(ax)
        s.surface(S, color="series4", edge="series4", width=0.05, k=(0.35, 0.88))
        for circ in circles(i):
            for p in circ:
                s.arrow(p * 1.01, p * 1.01 + 0.28 * F(p), color="series1", width=0.6)
        for sg in (1, -1):
            s.dot(sg * E[i] * 1.01, r=0.045)
        s.draw()
        ax.label((0, 0, -1.05), NAMES[i], pos="below")
