"""G5, Chapter 8, fig:cell-reflection. A reflection of S^2 reverses orientation.

The sphere is seen from the front: the viewer looks along +y, so the picture shows the coordinates (x, z), and the
plane x = 0 is seen edge on, as the vertical diameter (dashed). The small circle c is the set of points at angle RHO
from the unit vector Q on the front right; it is parametrized by Q cos(RHO) + (e1 cos t + e2 sin t) sin(RHO) with
e1 x e2 = Q, so it runs counterclockwise as seen from outside. Its image r(c) under r(x, y, z) = (-x, y, z) sits on
the front left. The program checks that the projected c has positive signed area (counterclockwise on the page) and
the projected r(c) negative area (clockwise), and that the Jacobian of r has determinant -1.
"""

import numpy as np

from mhb.figlib import FULL, figure

Q = np.array([0.55, -0.70, 0.25])
Q = Q / np.linalg.norm(Q)
RHO = 0.32
E1 = np.cross([0.0, 0.0, 1.0], Q)
E1 /= np.linalg.norm(E1)
E2 = np.cross(Q, E1)
assert np.allclose(np.cross(E1, E2), Q)

T = np.linspace(0, 2 * np.pi, 97)
C = np.array([Q * np.cos(RHO) + (E1 * np.cos(t) + E2 * np.sin(t)) * np.sin(RHO) for t in T])
REFL = np.diag([-1.0, 1.0, 1.0])
RC = C @ REFL.T
assert abs(np.linalg.det(REFL) + 1) < 1e-12
assert (C[:, 1] < 0).all() and (RC[:, 1] < 0).all()        # both circles lie on the front half


def area(pts):
    x, y = pts[:, 0], pts[:, 1]
    return 0.5 * np.sum(x[:-1] * y[1:] - x[1:] * y[:-1])


PC, PRC = C[:, [0, 2]], RC[:, [0, 2]]
assert area(PC) > 0 and area(PRC) < 0

ALT = ("A sphere seen from the front, with its equator and a dashed vertical diameter for the mirror plane. On the "
       "right a small circle c with an arrow turning counterclockwise; on the left its mirror image r of c with an "
       "arrow turning clockwise. A curved arrow labelled r goes from c to r of c.")


def ell(c, cx, cy, rx, ry, a0, a1, **kw):
    t = np.radians(np.linspace(a0, a1, 120))
    c.path(np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], axis=1), **kw)


@figure("g5-cell-reflection", size=(FULL * 0.7, 2.0), alt=ALT)
def plot(c):
    t = np.linspace(0, 2 * np.pi, 145)[:-1]
    c.region(np.stack([np.cos(t), np.sin(t)], axis=1), color="accent", k=0.93)
    c.circle((0, 0), 1.0, color="ink", width=0.8)
    ell(c, 0, 0, 1.0, 0.3, 180, 360, color="muted", width=0.5)
    ell(c, 0, 0, 1.0, 0.3, 0, 180, color="muted", width=0.5, dash="dashed")
    c.segment((0, -1.18), (0, 1.18), color="muted", width=0.7, dash="dashed")
    c.path(PC, color="accent", width=1.2)
    c.path(PRC, color="accent", width=1.2)
    c.arrow(PC[30], PC[34], color="accent", width=1.2)
    c.arrow(PRC[30], PRC[34], color="accent", width=1.2)
    c.label(PC[:-1].mean(axis=0) + np.array([0.0, 0.14]), "c", pos="center", size="footnotesize")
    c.label(PRC[:-1].mean(axis=0) + np.array([0.0, 0.14]), "r(c)", pos="center", size="footnotesize")
    arc = np.array([[0.5 * np.cos(s), 0.72 + 0.16 * np.sin(s)] for s in np.linspace(0.25, np.pi - 0.25, 40)])
    c.path(arc, color="ink", width=0.7, arrow="->")
    c.label((0, 0.7), "r", pos="below", size="footnotesize", halo=True)
    c.view(-1.3, 1.3, -1.2, 1.2)
