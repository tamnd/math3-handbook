"""P1, Chapter 8, fig:ce-projection. The conditional expectation as an orthogonal projection.

A picture in three dimensions of the space of random variables with a finite second moment. The horizontal plane
holds the functions of X, and the line in it holds the constants. The program places Y = (2, 1.5, 1.8), so that
E[Y | X] = (2, 1.5, 0) is the foot of the perpendicular to the plane and E[Y] = (2, 0, 0) is the foot on the line,
picks another function h(X) = (0.8, 2.3, 0) in the plane, and checks the right angles and the Pythagoras identity
|Y - h|^2 = |Y - E[Y | X]|^2 + |E[Y | X] - h|^2.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style, tint

Y = np.array([2.0, 1.5, 1.8])
CE = np.array([Y[0], Y[1], 0.0])
M = np.array([Y[0], 0.0, 0.0])
H = np.array([0.8, 2.3, 0.0])
E1, E2 = np.array([1.0, 0, 0]), np.array([0, 1.0, 0])
assert abs((Y - CE) @ E1) < 1e-12 and abs((Y - CE) @ E2) < 1e-12
assert abs((CE - M) @ E1) < 1e-12 and abs((Y - M) @ E1) < 1e-12
assert abs((Y - H) @ (Y - H) - ((Y - CE) @ (Y - CE) + (CE - H) @ (CE - H))) < 1e-12
assert np.linalg.norm(Y - H) > np.linalg.norm(Y - CE)
PLANE = [(-0.6, -0.6, 0), (3.4, -0.6, 0), (3.4, 3.0, 0), (-0.6, 3.0, 0)]
ALT = ("A shaded horizontal plane, labelled functions of X, with a line in it labelled constants. A point Y above "
       "the plane is joined by a vertical segment to its foot E[Y | X] in the plane, with a right angle. From the "
       "foot, a segment in the plane meets the line of constants at right angles at E[Y]. Another point h(X) in the "
       "plane is joined to Y by a longer segment.")


def right_angle(c, v, a, b, s=0.22):
    a, b = a / np.linalg.norm(a), b / np.linalg.norm(b)
    c.path([v + s * a, v + s * (a + b), v + s * b], color="ink", width=style.CTRL)


@figure("p1-projection", size=(WIDE, 2.6), view=(-60, 22), alt=ALT)
def projection(c):
    c.polygon3(PLANE, k=0.88, edge="muted")
    c.segment3((-0.6, 0, 0), (3.4, 0, 0), color="muted", width=style.VECTOR)
    c.text((3.4, 0, 0), "constants", pos="right", size="footnotesize", color="muted")
    c.text((-0.6, 3.0, 0), "functions of $X$", pos="left", size="footnotesize", color="accent", halo=True)
    c.segment3(Y, CE, color="accent", width=style.CURVE)
    c.segment3(CE, M, color="accent", width=style.VECTOR, dash="dashed")
    c.segment3(Y, M, color="muted", width=style.GRID, dash="dashed")
    c.segment3(Y, H, color="ink", width=style.VECTOR)
    c.segment3(CE, H, color="muted", width=style.GRID)
    right_angle(c, CE, Y - CE, H - CE)
    right_angle(c, M, CE - M, E1)
    c.point(Y, r"Y", pos="above")
    c.point(CE, r"\mathbb{E}[Y \mid X]", pos="below right", color="accent")
    c.point(M, r"\mathbb{E}[Y]", pos="below", color="accent")
    c.point(H, r"h(X)", pos="below left")
