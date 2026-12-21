"""G4, Chapter 12, fig:lgp-sphere-quotient.

The submersion pi(A) = A e_3 from SO(3) onto S^2, with a rotation A drawn as the frame (A e_1, A e_2, A e_3) of
arrows of length 0.45 placed at the point A e_3 of the unit sphere. (a) Frames over four points u of the upper
half of the sphere, with A the rotation about the axis e_3 x u that takes e_3 to u, followed by a turn about u by a
different angle for each point. (b) The fibre over one point u: the six frames A R(e_3, 2 pi k/6), k = 0, ..., 5,
of the coset A SO(2). Their third arrows all equal u; their first arrows form a fan in the tangent plane at u.

The program checks that each A is a rotation with A e_3 = u, and that each frame of the fibre is a rotation with
the third column u, so pi is constant on the coset A SO(2).
"""

import math

import numpy as np

from g4kit import Scene, grid, rotation, sphere
from mhb.figlib import FULL, figure

E3 = np.array([0.0, 0.0, 1.0])


def lift(u, turn):
    """A rotation that takes e_3 to the unit vector u: the rotation about e_3 x u, then a turn about u."""
    axis = np.cross(E3, u)
    ang = math.acos(max(-1.0, min(1.0, u @ E3)))
    A = rotation(axis, ang) if np.linalg.norm(axis) > 1e-9 else np.eye(3)
    return rotation(u, turn) @ A


POINTS = [sphere(lon, lat) for lon, lat in ((-1.6, 0.15), (-0.55, 0.3), (0.55, 0.15), (-0.9, 1.1))]
FRAMES = [lift(u, t) for u, t in zip(POINTS, (0.0, 0.8, 1.9, 2.7))]
for u, A in zip(POINTS, FRAMES):
    assert np.allclose(A.T @ A, np.eye(3)) and abs(np.linalg.det(A) - 1) < 1e-12 and np.allclose(A @ E3, u)
U = sphere(0.45, 0.4)
A0 = lift(U, 0.0)
FIBRE = [A0 @ rotation(E3, 2 * math.pi * k / 6) for k in range(6)]
for B in FIBRE:
    assert abs(np.linalg.det(B) - 1) < 1e-12 and np.allclose(B[:, 2], U)
SPH = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 28, 14)
L = 0.45
ALT = ("Two panels, each a faint sphere. On the left, four small frames of three arrows stand on the sphere at "
       "four points, each with one arrow pointing straight out of the sphere. On the right, six frames stand at "
       "one point: they share the outward arrow, and their other arrows fan around it in the tangent plane.")


def frame(s, A, cols=("series1", "series2", "ink"), widths=(0.8, 0.6, 0.8)):
    p = A[:, 2]
    for k in range(3):
        s.arrow(p, p + L * A[:, k], color=cols[k], width=widths[k], bias=0.2)


@figure("g4-lgp-sphere-quotient", size=(FULL, 2.4), panels=2, view=(-40, 20), share=True, alt=ALT)
def sphere_quotient(a, b):
    s = Scene(a)
    s.surface(SPH, color="muted", edge="light", width=0.1, k=(0.85, 0.96))
    for A in FRAMES:
        frame(s, A)
        s.dot(A[:, 2], r=0.022, bias=0.25)
    s.draw()
    F = FRAMES[0]
    a.label(F[:, 2] + L * F[:, 2], r"A\mathbf{e}_3", pos="above", size="scriptsize")
    a.label(F[:, 2] + L * F[:, 0], r"A\mathbf{e}_1", pos="below", color="series1", size="scriptsize")
    a.label(F[:, 2] + L * F[:, 1], r"A\mathbf{e}_2", pos="right", color="series2", size="scriptsize")
    s = Scene(b)
    s.surface(SPH, color="muted", edge="light", width=0.1, k=(0.85, 0.96))
    for k, B in enumerate(FIBRE):
        frame(s, B, widths=(0.8 if k == 0 else 0.55, 0.45, 0.8))
    s.dot(U, r=0.022, bias=0.25)
    s.draw()
    b.label(U, "u", pos="below left", size="footnotesize", halo=True)
    b.label(U + L * U, r"A\mathbf{e}_3", pos="above", size="scriptsize")
    b.label(U + L * FIBRE[0][:, 0], r"A\mathbf{e}_1", pos="right", color="series1", size="scriptsize", halo=True)
