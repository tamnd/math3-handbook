"""G12, Chapter 11, fig:ncss-involution.

The Lie algebra sl(2, R) with the cone where the Killing form is 0, the line k inside it and the plane p.

The program checks with random matrices that kappa(X, X) = 8(x^2 + y^2 - z^2), that theta X = -X^T fixes the z-axis and
is -1 on the plane z = 0, and that the plane meets the cone only in 0.
"""

import math

import numpy as np

from g12glieakit import Scene
from mhb.figlib import FULL, figure

BASIS = [np.array(m, float) for m in ([[1, 0], [0, -1]], [[0, 1], [1, 0]], [[0, 1], [-1, 0]])]


def coords(m):
    return np.array([m[0, 0], (m[0, 1] + m[1, 0]) / 2, (m[0, 1] - m[1, 0]) / 2])


def ad(m):
    return np.stack([coords(m @ b - b @ m) for b in BASIS], axis=1)


rng = np.random.default_rng(1)
for x, y, z in rng.normal(size=(50, 3)):
    m = x * BASIS[0] + y * BASIS[1] + z * BASIS[2]
    assert math.isclose(np.trace(ad(m) @ ad(m)), 8 * (x * x + y * y - z * z), abs_tol=1e-9)
    assert np.allclose(coords(-m.T), (-x, -y, z))
    assert np.trace(ad(m - z * BASIS[2]) @ ad(m - z * BASIS[2])) > 0
TOP, S = 1.25, 1.5
ANG = np.linspace(0, 2 * math.pi, 49)
ALT = ("A double cone with a vertical axis and a horizontal plane through its tip. The line k is the axis of the cone and "
       "the plane is called p. The plane touches the cone only at the tip.")


@figure("g12-ncss-involution", size=(0.62 * FULL, 2.7), view=(-60, 17), alt=ALT)
def picture(c):
    s = Scene(c)
    for sign in (1, -1):
        s.surface(lambda z, t: (z * math.cos(t), z * math.sin(t), sign * z), np.linspace(0, TOP, 9), ANG, "accent")
    g = np.linspace(-S, S, 13)
    s.surface(lambda x, y: (x, y, 0.0), g, g, "ink", k=(0.72, 0.9), opacity=0.8)
    s.draw()
    c.path([(0, 0, -TOP), (0, 0, TOP)], color="ink", width=0.7, dash="dashed")
    c.path([(0, 0, TOP), (0, 0, TOP + 0.65)], color="ink", width=1.2)
    c.path([(0, 0, -TOP - 0.38), (0, 0, -TOP - 0.75)], color="ink", width=1.2)
    c.point((0, 0, 0), r=2.0)
    c.label((0, 0, TOP + 0.65), r"\mathfrak{k}", pos="right", gap=5)
    c.label((S, -S, 0), r"\mathfrak{p}", pos="below", gap=5)
    a = math.radians(30)
    c.label((TOP * math.cos(a), TOP * math.sin(a), TOP), r"\kappa = 0", pos="right", gap=6)
