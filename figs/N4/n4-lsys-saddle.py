"""N4, Chapter 2, fig:lsys-saddle. The phase portrait of the saddle x' = A x with A = [[1, 1], [4, 1]].

The eigenvalues are 3 and -1, with the eigenvectors (1, 2) and (1, -2). The program checks them, draws the two
eigenlines in the accent colour with arrows out along (1, 2) and in along (1, -2), and draws the orbits that enter
the window [-2, 2]^2 through its edge, computed from e^{tA} by scaling and squaring.
"""

import numpy as np
from n4kit import eigenlines, frame, portrait

from mhb.figlib import HALF, figure, style

A = np.array([[1.0, 1.0], [4.0, 1.0]])
BOX = (-2.0, 2.0, -2.0, 2.0)
assert np.allclose(A @ [1, 2], [3, 6]) and np.allclose(A @ [1, -2], [-1, 2])
assert np.linalg.det(A) < 0

ALT = ("A square window with two straight lines through the origin: one along (1, 2) with arrows pointing away "
       "from the origin, and one along (1, -2) with arrows pointing toward it. The other orbits are curves like "
       "hyperbolas: they come in near the second line, pass the origin, and leave near the first.")
H_IN = 2.6


@figure("n4-lsys-saddle", size=(HALF, H_IN), alt=ALT)
def saddle(c):
    frame(c, *BOX)
    pairs = eigenlines(c, A, BOX)
    assert sorted(round(lam) for lam, _ in pairs) == [-1, 3]
    for lam, v in pairs:
        for s in (1, -1):
            p, q = s * 1.1 * v, s * (1.1 + 0.3 * np.sign(lam)) * v
            c.arrow(tuple(p), tuple(q), color="accent", width=style.VECTOR)
    vu, vs = np.array([1.0, 2.0]) / 5 ** 0.5, np.array([1.0, -2.0]) / 5 ** 0.5
    starts = [tuple(sg * 3.0 * vs + e * vu) for sg in (1, -1) for m in (0.0004, 0.004, 0.02, 0.08, 0.3) for e in (m, -m)]
    portrait(c, A, BOX, starts=starts, t1=4.0, n=800, at=0.5)
    c.point((0, 0), color="ink", r=2.0)
