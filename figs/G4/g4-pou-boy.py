"""G4, Chapter 4, fig:pou-boy.

Boy's surface from the parametrization of Bryant and Kusner. For w in the closed unit disc let
d = w^6 + sqrt(5) w^3 - 1 and
g1 = -(3/2) Im(w (1 - w^4)/d), g2 = -(3/2) Re(w (1 + w^4)/d), g3 = Im((1 + w^6)/d) - 1/2,
and X(w) = (g1, g2, g3)/(g1^2 + g2^2 + g3^2). On the circle |w| = 1 the map takes the same value at w and -w, so it
is a map of the disc with antipodal boundary points glued, which is RP^2. The surface is drawn as a grid of
quadrilaterals over w = rho e^{i phi}, rho in [0, 1], phi in [0, 2 pi], from two directions: (a) from below along the
x^3-axis, its axis of threefold symmetry, and (b) from the side.

The function d vanishes at the three points w with w^3 = (3 - sqrt 5)/2, of modulus about 0.85, where g is
infinite and X tends to 0: there the three sheets pass through the triple point 0.

The program checks that X tends to 0 at these three points, that no grid point is one of them, that X(w) = X(-w) on the circle, that X(e^{2 pi i/3} w) is
X(w) turned by 120 degrees about the x^3-axis, and that the two partial derivatives of X in (rho, phi) are
independent at the grid points with rho > 0, the smallest singular value of the Jacobian divided by rho being at
least 1e-3, so that the drawn map is an immersion away from the centre of the polar grid.
"""

import cmath
import math

import numpy as np

from g4kit import Scene
from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

R5 = math.sqrt(5)


def X(w):
    d = w ** 6 + R5 * w ** 3 - 1
    g1 = -1.5 * (w * (1 - w ** 4) / d).imag
    g2 = -1.5 * (w * (1 + w ** 4) / d).real
    g3 = ((1 + w ** 6) / d).imag - 0.5
    g = g1 * g1 + g2 * g2 + g3 * g3
    return np.array([g1, g2, g3]) / g


NR, NP = 28, 144
RHO = np.linspace(0, 1, NR + 1)
PHI = np.linspace(0, 2 * math.pi, NP + 1)
GRID_W = np.array([[r * cmath.exp(1j * p) for p in PHI] for r in RHO])
GRID = np.array([[X(w) for w in row] for row in GRID_W])

POLES = [((3 - R5) / 2) ** (1 / 3) * cmath.exp(2j * math.pi * k / 3) for k in range(3)]
assert all(abs(w ** 6 + R5 * w ** 3 - 1) < 1e-12 for w in POLES)
assert all(np.linalg.norm(X(w + 1e-7)) < 1e-5 for w in POLES)
assert min(abs(w ** 6 + R5 * w ** 3 - 1) for w in GRID_W.ravel()) > 1e-3
ROT = np.array([[math.cos(2 * math.pi / 3), -math.sin(2 * math.pi / 3), 0],
                [math.sin(2 * math.pi / 3), math.cos(2 * math.pi / 3), 0], [0, 0, 1]])
OMEGA = cmath.exp(2j * math.pi / 3)
for p in np.linspace(0, 2 * math.pi, 73):
    w = cmath.exp(1j * p)
    assert np.allclose(X(w), X(-w), atol=1e-9)
    for r in (0.3, 0.7, 1.0):
        assert np.allclose(X(OMEGA * r * w), ROT.T @ X(r * w), atol=1e-9)
H = 1e-6
for r in RHO[1:]:
    for p in PHI[:-1]:
        J = np.array([(X((r + H) * cmath.exp(1j * p)) - X((r - H) * cmath.exp(1j * p))) / (2 * H),
                      (X(r * cmath.exp(1j * (p + H))) - X(r * cmath.exp(1j * (p - H)))) / (2 * H)])
        assert np.linalg.svd(J, compute_uv=False)[-1] / r > 1e-3

ALT = ("Two panels showing one shaded surface. On the left, seen along its axis of symmetry, the surface shows "
       "a round sheet in the middle, with three lobes curling around it and passing through one another. On the "
       "right, seen from the side, it looks like a dome with three folds that pass through one another.")


@figure("g4-pou-boy", size=(FULL, 2.8), panels=2, share=False, alt=ALT)
def boy(a, b):
    for ax, cam in ((a, Camera(-90, -89)), (b, Camera(-60, 15))):
        ax.camera = cam
        s = Scene(ax)
        s.surface(GRID, color="series1", edge="series1", width=0.02, k=(0.25, 0.85))
        s.draw()
