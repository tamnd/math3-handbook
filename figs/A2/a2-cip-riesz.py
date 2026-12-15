"""A2, Chapter 8, fig:cip-riesz. A linear functional on the plane and its Riesz vector.

The functional is phi(x, y) = 2x + y on R^2, the real picture of Section 8.3. Its Riesz vector is u = (2, 1), since
phi(v) = <u, v>. The lines phi = c for c = -1, 0, ..., 4 are drawn; they are perpendicular to u and lie 1/|u| =
1/sqrt 5 apart. The vector v = (1, 1.5) lies on the line phi = 3.5, and its orthogonal projection on the line of u is
(3.5/5) u. The method: the program checks that each line is perpendicular to u, the spacing, and phi(v) = 3.5 = |u|
times the length of the projection.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

u = np.array([2.0, 1.0])
phi = lambda p: float(u @ p)
d = np.array([-1.0, 2.0])                  # the direction of the level lines
assert phi(d) == 0
v = np.array([1.0, 1.5])
proj = phi(v) / (u @ u) * u
assert np.isclose(phi(v), 3.5) and np.isclose(np.linalg.norm(proj) * np.linalg.norm(u), 3.5)
assert np.isclose(np.linalg.norm(u / (u @ u)), 1 / np.sqrt(5))   # the spacing of the lines

ALT = ("Parallel slanted lines in the plane, labelled -1, 0, 1, 2, 3, 4 at their top ends. A coloured arrow u from the origin "
       "to (2, 1) crosses them at a right angle. A second arrow v from the origin to (1, 1.5) ends between the "
       "lines 3 and 4, and a dashed segment drops from its tip to the line of u at a right angle.")

X0, X1, Y0, Y1 = -1.6, 2.6, -0.9, 2.3


@figure("a2-cip-riesz", size=(WIDE, 2.6), alt=ALT)
def riesz(cv):
    cv.view(X0, X1, Y0, Y1)
    cv.axes(X0 + 0.1, X1 - 0.3, Y0 + 0.1, Y1 - 0.35, xticks=(), yticks=(), zero="0")
    for c in range(-1, 5):
        p0 = c / (u @ u) * u                 # the point of the line nearest to 0
        ya, yb = Y0 + 0.1, Y1 - 0.5
        a = p0 + d * ((ya - p0[1]) / d[1])
        b = p0 + d * ((yb - p0[1]) / d[1])
        cv.segment(a, b, color="muted", width=style.CONSTR)
        cv.label(b, str(c), pos="above", size="footnotesize", color="muted")
    cv.arrow((0, 0), u, color="accent", width=style.CURVE, label="u", pos="below right")
    cv.arrow((0, 0), v, color="ink", label="v", pos="above left")
    cv.segment(v, proj, color="ink", width=style.CTRL, dash="dashed")
    cv.right_angle(proj, v, (0, 0))
