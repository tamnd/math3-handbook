"""G3, Chapter 3, fig:rsf-opening.

Left: the parameter rectangle U = (4.6, 5.8) x (-0.6, 1.3) inside the square [0, 2 pi] x [-pi, pi]. Right: the
torus x(u, v) = ((a + r cos v) cos u, (a + r cos v) sin u, r sin v) with a = 2 and r = 0.8, and the image x(U), a
coordinate neighbourhood, darker, with its coordinate curves.

The method: the program checks on a grid that |x_u x x_v| = r (a + r cos v) > 0, by central differences, and that x
is one to one on U (the sides of U are shorter than 2 pi, and a grid of U has no two equal images).
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import FULL, figure

A, R = 2.0, 0.8
U0, U1, V0, V1 = 4.6, 5.8, -0.6, 1.3


def torus(u, v):
    return np.array([(A + R * math.cos(v)) * math.cos(u), (A + R * math.cos(v)) * math.sin(u), R * math.sin(v)])


for u in np.linspace(0, 2 * math.pi, 13):
    for v in np.linspace(-math.pi, math.pi, 13):
        xu, xv = partials(torus, u, v)
        assert abs(np.linalg.norm(np.cross(xu, xv)) - R * (A + R * math.cos(v))) < 1e-6
PATCH = grid(torus, U0, U1, V0, V1, 12, 12).reshape(-1, 3)
D = np.linalg.norm(PATCH[:, None, :] - PATCH[None, :, :], axis=2)
assert (D + np.eye(len(PATCH)) > 1e-3).all()
VIEW = (-60, 32)
ALT = ("Two panels. Left: a square of parameters with a small shaded rectangle U near its right side and a grid in it. Right: a torus; "
       "the image of the rectangle is a darker curved patch on its outer side facing the reader, with the images of the grid lines.")


def in_patch(u, v):
    return U0 <= u <= U1 and V0 <= v <= V1


@figure("g3-rsf-opening", size=(FULL, 2.6), panels=2, ratios=(0.8, 1.2), share=False, view=VIEW, alt=ALT)
def opening(a, b):
    tp = 2 * math.pi
    a.polygon([(0, -math.pi), (tp, -math.pi), (tp, math.pi), (0, math.pi)], color="muted", width=0.6)
    a.region([(U0, V0), (U1, V0), (U1, V1), (U0, V1)], color="accent", edge="accent")
    for t in np.linspace(U0, U1, 5):
        a.segment((t, V0), (t, V1), color="accent", width=0.4)
    for t in np.linspace(V0, V1, 5):
        a.segment((U0, t), (U1, t), color="accent", width=0.4)
    a.label(((U0 + U1) / 2, V1), "U", pos="above")
    a.label((tp, -math.pi), "2\\pi", pos="below", size="footnotesize")
    a.label((0, math.pi), "\\pi", pos="left", size="footnotesize")
    a.label((0, -math.pi), "-\\pi", pos="left", size="footnotesize")
    a.label((tp / 2, -math.pi), "u", pos="below")
    a.label((0, 1.2), "v", pos="left")
    s = Scene(b)
    nu, nv = 48, 24
    us, vs = np.linspace(0, 2 * math.pi, nu + 1), np.linspace(-math.pi, math.pi, nv + 1)
    P = grid(torus, 0, 2 * math.pi, -math.pi, math.pi, nu, nv)
    s.surface(P, color="muted", edge="muted", width=0.08, k=(0.55, 0.95),
              skip=lambda i, j: in_patch((us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2))
    Q = grid(torus, U0, U1, V0, V1, 8, 8)
    s.surface(Q, color="accent", edge="accent", width=0.1, k=(0.3, 0.7))
    for t in np.linspace(U0, U1, 5):
        s.curve([torus(t, w) for w in np.linspace(V0, V1, 30)], color="accent", width=0.5)
    for t in np.linspace(V0, V1, 5):
        s.curve([torus(w, t) for w in np.linspace(U0, U1, 30)], color="accent", width=0.5)
    s.draw()
    b.label(torus(U1, V1), "\\mathbf{x}(U)", pos="above right")
