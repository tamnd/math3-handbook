"""N4, Chapter 9, fig:lzn-competition. Two competing species with four equilibria.

x' = x(3 - x - 2y), y' = y(2 - x - y) on the closed quadrant. The equilibria are (0, 0) (an unstable node with the
eigenvalues 3 and 2), (3, 0) and (0, 2) (stable nodes) and (1, 1) (a saddle with the eigenvalues -1 +- sqrt 2). The
stable manifold of the saddle (accent) divides the quadrant: above it the orbits go to (0, 2), below it to (3, 0).
Its unstable manifold (dashed accent) joins the saddle to the two nodes. The program checks the Jacobian matrices and
that the two unstable branches end at (3, 0) and (0, 2).
"""

import math

import numpy as np
from n4kit import draw_orbit, rk4

from mhb.figlib import FULL, figure, style

BOX = (0.0, 3.6, 0.0, 2.5)
EQ = [(0.0, 0.0), (3.0, 0.0), (0.0, 2.0), (1.0, 1.0)]


def f(t, z):
    x, y = z
    return [x * (3 - x - 2 * y), y * (2 - x - y)]


def g(t, z):
    """The reversed field, set to zero far out so that the backward branch that leaves the window stops."""
    if max(abs(z[0]), abs(z[1])) > 10:
        return [0.0, 0.0]
    return [-v for v in f(t, z)]


def jac(x, y):
    return np.array([[3 - 2 * x - 2 * y, -2 * x], [-y, 2 - x - 2 * y]])


for p in EQ:
    assert max(abs(v) for v in f(0, p)) == 0
W = [np.sort(np.linalg.eigvals(jac(*p)).real) for p in EQ]
assert np.allclose(W[0], [2, 3]) and np.allclose(W[1], [-3, -1]) and np.allclose(W[2], [-2, -1])
assert np.allclose(W[3], [-1 - math.sqrt(2), -1 + math.sqrt(2)])
w, V = np.linalg.eig(jac(1.0, 1.0))
w, V = w.real, V.real
VS, VU = V[:, np.argmin(w)], V[:, np.argmax(w)]
UNST = [rk4(f, np.array([1.0, 1.0]) + s * 1e-5 * VU, 0.0, 40.0, 4000)[1] for s in (1, -1)]
ends = sorted((round(float(u[-1][0]), 3), round(float(u[-1][1]), 3)) for u in UNST)
assert ends == [(0.0, 2.0), (3.0, 0.0)], ends
STAB = [rk4(g, np.array([1.0, 1.0]) + s * 1e-5 * VS, 0.0, t, 1600)[1] for s, t in ((1, 12.0), (-1, 12.0))]
assert all(np.isfinite(b).all() for b in STAB)
STARTS = [(3.6, 0.6), (3.6, 1.4), (3.6, 2.2), (2.2, 2.5), (1.2, 2.5), (0.3, 2.5), (0.05, 0.02), (0.02, 0.05),
          (0.05, 0.05), (0.2, 0.01), (0.01, 0.2)]
ORBITS = []
for p in STARTS:
    ORBITS.append(rk4(f, np.array(p), 0.0, 12.0, 2400)[1])

ALT = ("The quadrant of x and y up to x = 3.6 and y = 2.5. Four dots: an open circle at the origin, filled dots at "
       "(3, 0) and (0, 2), and an open circle at (1, 1). An accent curve runs from the origin through (1, 1) up to "
       "the upper right corner. Dashed accent curves go from (1, 1) to (3, 0) and to (0, 2). The other curves come "
       "from the origin or from the edges and end at (3, 0) below the accent curve and at (0, 2) above it.")
H_IN = 2.3


@figure("n4-lzn-competition", size=(FULL * 0.62, H_IN), alt=ALT)
def competition(c):
    c.view(*BOX)
    c.segment((0, 0), (BOX[1], 0), color="light", width=style.GRID)
    c.segment((0, 0), (0, BOX[3]), color="light", width=style.GRID)
    for o in ORBITS:
        draw_orbit(c, o, BOX, at=0.25, width=style.VECTOR)
    for s in STAB:
        draw_orbit(c, s[::-1], BOX, at=0.6, color="accent", width=style.CTRL)
    for u in UNST:
        draw_orbit(c, u, BOX, at=0.5, color="accent", width=style.CTRL, dash="dashed")
    c.point((0.0, 0.0), hollow=True, r=2.0)
    c.point((1.0, 1.0), hollow=True, r=2.0)
    c.point((3.0, 0.0), r=2.0)
    c.point((0.0, 2.0), r=2.0)
    c.text((1.0, 1.0), "saddle", pos="right", color="muted", size="footnotesize", halo=True)
    c.text((3.0, 0.0), "stable node", pos="below", color="muted", size="footnotesize", halo=True)
    c.text((0.0, 2.0), "stable node", pos="left", color="muted", size="footnotesize", halo=True)
    c.text((0.0, 0.0), "unstable node", pos="below right", color="muted", size="footnotesize", halo=True)
    c.label((BOX[1], 0), "x", pos="above left", color="muted", size="footnotesize", halo=True)
    c.label((0, BOX[3]), "y", pos="below right", color="muted", size="footnotesize", halo=True)
