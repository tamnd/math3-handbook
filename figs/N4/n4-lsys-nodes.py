"""N4, Chapter 2, fig:lsys-nodes. Three stable nodes side by side.

(a) A = [[-2, 1], [1, -2]] with the eigenvalues -1 (eigenvector (1, 1)) and -3 (eigenvector (1, -1)): the orbits
enter tangent to the slow line (1, 1). (b) A = -I, the star node, whose orbits are rays. (c) A = [[-1, 1], [0, -1]],
the degenerate node with one eigenline, the first axis. Each panel draws the orbits that enter the window
[-2, 2]^2 through its edge, from e^{tA}. The program checks the eigenvalues and, for (a), that an orbit off the
lines ends parallel to (1, 1).
"""

import numpy as np
from n4kit import eigenlines, frame, linear_orbit, portrait

from mhb.figlib import FULL, figure

BOX = (-2.0, 2.0, -2.0, 2.0)
MATS = [np.array([[-2.0, 1.0], [1.0, -2.0]]), -np.eye(2), np.array([[-1.0, 1.0], [0.0, -1.0]])]
CAPS = ["two eigenvalues", "star node", "degenerate node"]

assert np.allclose(sorted(np.linalg.eigvals(MATS[0]).real), [-3, -1])
assert np.allclose(np.linalg.eigvals(MATS[2]), [-1, -1])
END = linear_orbit(MATS[0], (2.0, -1.0), 0.0, 10.0)[-1]
assert abs(END[0] / END[1] - 1) < 1e-6

ALT = ("Three square panels of orbits that all run into the origin. Left: curves that bend to come in along the "
       "diagonal line through (1, 1), drawn in the accent colour together with the line through (1, -1). Middle: "
       "straight rays into the origin. Right: curves that turn and come in along the horizontal axis, the one "
       "eigenline.")
H_IN = 1.95


@figure("n4-lsys-nodes", size=(FULL, H_IN), panels=3, alt=ALT)
def nodes(a, b, d):
    for c, A, cap in zip((a, b, d), MATS, CAPS, strict=True):
        frame(c, *BOX)
        c.caption = cap
        if cap != "star node":
            eigenlines(c, A, BOX)
        portrait(c, A, BOX, t1=10.0, n=600, at=0.25)
        c.point((0, 0), color="ink", r=2.0)
