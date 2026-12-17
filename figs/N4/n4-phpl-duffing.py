"""N4, Chapter 11, fig:phpl-duffing. The portrait of x' = y, y' = x - x^3 - y/4 on [-2, 2] x [-1.6, 1.6].

The grey orbits come from alg:phpl-portrait with a 5 by 4 grid, h = 0.02, N = 2000 steps and the speed 0.03. The
separatrices of the saddle come from points 1e-5 away from it along the eigenvectors, by backward steps for the two
that enter it (accent) and forward steps for the two that leave it (dashed). The program checks the eigenvalues
0.883 and -1.133 of the saddle and -0.125 +- 1.409 i of the foci, as the text gives them, and that each orbit that
leaves the saddle ends near a focus.
"""

import numpy as np
from n4kit import draw_orbit, frame
from phplkit import grid_portrait, jacobian, separatrices, tolist

from mhb.figlib import WIDE, figure, style

BOX = (-2.0, 2.0, -1.6, 1.6)


def duff(p):
    return np.array([p[1], p[0] - p[0] ** 3 - 0.25 * p[1]])


lam0 = sorted(np.linalg.eigvals(jacobian(duff, (0, 0))).real)
assert abs(lam0[0] + 1.133) < 1e-3 and abs(lam0[1] - 0.883) < 1e-3, lam0
for s in (1, -1):
    ev = np.linalg.eigvals(jacobian(duff, (s, 0)))
    assert np.allclose(ev.real, -0.125, atol=1e-6) and abs(abs(ev[0].imag) - 1.409) < 1e-3, ev

GRID = grid_portrait(duff, BOX, 5, 4, 0.02, 2000, 0.03)
STABLE, UNSTABLE = separatrices(duff, (0, 0), (-6, 6, -6, 6), h=0.01, n=5000)
for u in UNSTABLE:
    assert min(np.hypot(u[-1][0] - s, u[-1][1]) for s in (1, -1)) < 0.05, u[-1]
STABLE = [s[s[:, 0] ** 2 + s[:, 1] ** 2 < 30] for s in STABLE]

ALT = ("A rectangle filled with grey curves that spiral into two dots at x = -1 and x = 1. Two accent curves come "
       "in to the origin from the upper left and lower right, winding between the two families of spirals; two "
       "dashed curves leave the origin and spiral into the dots.")


@figure("n4-phpl-duffing", size=(WIDE, 2.6), alt=ALT)
def duffing(c):
    frame(c, *BOX)
    for g in GRID:
        if len(g) > 2:
            draw_orbit(c, tolist(g[::6]), BOX, at=0.25, color="muted", width=style.CONSTR)
    for s in STABLE:
        draw_orbit(c, tolist(s[::4]), BOX, at=0.6, color="accent", width=style.CURVE)
    for u in UNSTABLE:
        draw_orbit(c, tolist(u[::4]), BOX, at=0.15, color="ink", width=style.CTRL, dash="dashed")
    for s in (1, -1):
        c.point((s, 0), color="ink", r=2.0)
    c.point((0, 0), hollow=True, r=2.0)
