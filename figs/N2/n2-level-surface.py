"""N2, Chapter 8, fig:inv-level-surface.

The level surface x^2 + 2y^2 + 3z^2 = 6 of F(x, y, z) = x^2 + 2y^2 + 3z^2, an ellipsoid. The value 6 is regular,
since grad F = (2x, 4y, 6z) is zero only at the origin, which is not on the surface. At a = (1, 1, 1) the gradient
(2, 4, 6) is normal to the surface, and the tangent plane x + 2y + 3z = 6 is the set a + ker DF(a).

The method: the program checks that the parametrization (sqrt(6) sin s cos t, sqrt(3) sin s sin t, sqrt(2) cos s)
lies on the surface, that a lies on it, and that the two vectors spanning the drawn patch of the tangent plane are
orthogonal to the gradient at a. It also checks that the patch lies outside the ellipsoid (F >= 6 on it), as it
must for a convex surface.
"""

import math

import numpy as np

from _surf import Mesh
from mhb.figlib import figure

F = lambda p: p[0] ** 2 + 2 * p[1] ** 2 + 3 * p[2] ** 2
S = lambda s, t: np.array([math.sqrt(6) * math.sin(s) * math.cos(t), math.sqrt(3) * math.sin(s) * math.sin(t),
                           math.sqrt(2) * math.cos(s)])
for s in np.linspace(0, 3, 7):
    for t in np.linspace(0, 6, 7):
        assert abs(F(S(s, t)) - 6) < 1e-12
A = np.array([1.0, 1.0, 1.0])
assert F(A) == 6
N = np.array([2.0, 4.0, 6.0])
U = np.array([2.0, -1.0, 0.0]) / math.sqrt(5)
V = np.cross(N, U)
V = V / np.linalg.norm(V)
assert abs(U @ N) < 1e-12 and abs(V @ N) < 1e-12
R = 0.8
for e in np.linspace(-1, 1, 9):
    for f in np.linspace(-1, 1, 9):
        assert F(A + R * (e * U + f * V)) >= 6 - 1e-12

ALT = ("An egg-shaped closed surface, longest along the x-axis. At a point on its upper front part a flat square "
       "patch touches it, and an arrow leaves the point at a right angle to the patch, pointing away from the "
       "surface.")

NS, NT = 12, 28


@figure("n2-level-surface", size=(3.6, 2.8), view=(40, 22), alt=ALT)
def level_surface(a):
    mesh = Mesh(a)
    mesh.axes((3.3, 2.5, 2.6))
    ss = np.linspace(0, math.pi, NS + 1)
    ts = np.linspace(0, 2 * math.pi, NT + 1)
    for i in range(NS):
        for j in range(NT):
            quad = [S(ss[i], ts[j]), S(ss[i + 1], ts[j]), S(ss[i + 1], ts[j + 1]), S(ss[i], ts[j + 1])]
            mesh.cell(quad, fill="accent", k=0.55, opacity=0.8, width=0.3)
    # The surface lies on one side of its tangent plane at a and the eye on the other, so the patch and the
    # normal come after every cell of the surface.
    assert N @ a.camera.eye > 0
    patch = [A + R * (e * U + f * V) for e, f in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    mesh.cell(patch, fill="ink", k=0.85, opacity=0.85, edge="ink", width=0.5, bias=1e3)
    mesh.segment(A, A + 0.22 * N, color="ink", width=0.9, arrow=True, bias=2e3)
    mesh.draw()
    a.label(A + 0.22 * N, r"\nabla F(\mathbf{a})", pos="right", halo=True)
    a.point(A)
    a.label(A, r"\mathbf{a}", pos="below left")
