"""G4, Chapter 12, fig:lgp-hyperboloid.

The hyperbolic plane as a homogeneous space. (a) The upper sheet of x^2 + y^2 - z^2 = -1, the points
(sinh r cos u, sinh r sin u, cosh r) for r <= 1.5, seen from above so that the inside of the bowl shows. The curves are
lifted by 0.03 in z, so that the faces do not cover them. The horizontal circles r = 0.5, 1, 1.5 are orbits of the
stabilizer O(2) of e_3. The boost B_r in the xz-plane moves e_3 along the hyperbola (sinh r, 0, cosh r). A marked
point p is reached from e_3 by the boost B_1 and then the rotation by 2 about the z-axis. (b) The affine group acting
on the upper half-plane by z -> a z + b. The grid shows the images a i + b of i for a in {1/2, 1, 2, 3} (the
horizontal lines) and b in {-2, ..., 2} (the vertical lines). Arrows show the subgroup b = 0 moving i up the
imaginary axis and the subgroup a = 1 moving i along the line Im z = 1.

The program checks that B_r and the rotations preserve the form x^2 + y^2 - z^2 and fix the sheet, that
R(e_3, 2) B_1 e_3 = p, and that z -> a z + b sends i to b + a i and keeps the upper half-plane.
"""

import math

import numpy as np

from g4kit import Scene, grid
from mhb.figlib import FULL, Camera, figure

J = np.diag([1.0, 1.0, -1.0])


def boost(r):
    return np.array([[math.cosh(r), 0, math.sinh(r)], [0, 1, 0], [math.sinh(r), 0, math.cosh(r)]])


def rot(t):
    return np.array([[math.cos(t), -math.sin(t), 0], [math.sin(t), math.cos(t), 0], [0, 0, 1]])


def sheet(r, u):
    return np.array([math.sinh(r) * math.cos(u), math.sinh(r) * math.sin(u), math.cosh(r)])


E3 = np.array([0.0, 0.0, 1.0])
for M in (boost(0.7), boost(-1.2), rot(2.0)):
    assert np.allclose(M.T @ J @ M, J) and (M @ E3)[2] > 0
P = sheet(1.0, 2.0)
assert np.allclose(rot(2.0) @ boost(1.0) @ E3, P)
for a, b in ((0.5, -1.0), (2.0, 1.5)):
    assert a * 1j + b == complex(b, a)
    for z in (0.3 + 0.2j, -2 + 5j):
        assert (a * z + b).imag > 0
SHEET = grid(sheet, 0, 1.5, 0, 2 * math.pi, 9, 36)
UP = np.array([0.0, 0.0, 0.03])
ALT = ("Two panels. On the left, a bowl-shaped surface opening upward, with three horizontal circles on it, a curve "
       "through its lowest point that climbs up two opposite sides, and a path from the lowest point up that curve "
       "and then around a circle to a marked point. On the right, a grid of horizontal and vertical lines in the "
       "upper half-plane, with an arrow up the vertical axis from the point i and an arrow along the horizontal line "
       "through i.")


@figure("g4-lgp-hyperboloid", size=(FULL, 2.4), panels=2, ratios=(1, 1.15), share=False, alt=ALT)
def hyperboloid(a, b):
    a.camera = Camera(-60, 34)
    s = Scene(a)
    s.surface(SHEET, color="muted", edge="light", width=0.1, k=(0.82, 0.95))
    for r in (0.5, 1.0, 1.5):
        s.curve([sheet(r, u) + UP for u in np.linspace(0, 2 * math.pi, 97)], color="series1", width=0.7, bias=0.08)
    s.curve([sheet(r, 0.0) + UP for r in np.linspace(-1.5, 1.5, 61)], color="series2", width=0.9, bias=0.1)
    s.curve([sheet(1.0, u) + UP for u in np.linspace(0, 2.0, 41)], color="series3", width=1.1, bias=0.12)
    s.arrow(sheet(1.0, 1.7) + UP, sheet(1.0, 2.0) + UP, color="series3", width=1.1, bias=0.14)
    s.dot(E3 + UP, r=0.05, bias=0.2)
    s.dot(P + UP, r=0.05, color="series3", bias=0.2)
    s.draw()
    a.label(E3, r"\mathbf{e}_3", pos="below", size="footnotesize")
    a.label(P, "p", pos="left", color="series3", size="footnotesize", halo=True)
    a.label(sheet(1.4, 0.0), r"B_r \mathbf{e}_3", pos="right", color="series2", size="footnotesize", halo=True)
    a.label(sheet(1.5, -1.6), r"O(2)", pos="below", color="series1", size="footnotesize")
    b.view(-2.7, 2.7, -0.35, 3.45)
    for y in (0.5, 1.0, 2.0, 3.0):
        b.path([(-2.4, y), (2.4, y)], color="light", width=0.5)
    for x in (-2, -1, 0, 1, 2):
        b.path([(x, 0), (x, 3.2)], color="light", width=0.5)
    b.arrow((-2.6, 0), (2.6, 0), color="muted", width=0.5)
    b.arrow((0, -0.3), (0, 3.4), color="muted", width=0.5)
    for y in (0.5, 1.0, 2.0, 3.0):
        for x in (-2, -1, 0, 1, 2):
            b.point((x, y), r=0.9, color="muted")
    b.arrow((0, 1.0), (0, 2.85), color="series2", width=1.0)
    b.arrow((0, 1.0), (1.85, 1.0), color="series1", width=1.0)
    b.point((0, 1.0), r=1.6, label="i", pos="left", size="footnotesize")
    b.label((0, 2.4), "b = 0", pos="left", color="series2", size="footnotesize")
    b.label((1.4, 1.0), "a = 1", pos="above", color="series1", size="footnotesize")
    b.label((2.6, 0), r"\operatorname{Re} z", pos="below", color="muted", size="footnotesize")
