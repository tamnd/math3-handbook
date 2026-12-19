"""A1, Chapter 9, fig:dynamics-opening. The flow of x' = A x for the saddle A = [[1, 1], [4, 1]].

The eigenvalues are 3 and -1 with the eigenvectors (1, 2) and (1, -2). The solutions start near the line of (1, -2),
at the distance 2.9 from the origin and an offset e along (1, 2). In the coordinates of the eigenvectors a solution
keeps a^3 b fixed, so the offset e = r^4 / 2.9^3 makes it pass at the coordinates (r, r), and run for 0 <= t <= 4. The two eigenlines
are drawn in the accent, with arrows out on the line of 3 and in on the line of -1. The method: the program computes
each solution from the eigenvectors and checks it against the series of e^{tA} (c9kit.flow).
"""

import numpy as np

from c9kit import eigenlines, flow, frame, orbit

from mhb.figlib import figure, style

A = np.array([[1.0, 1.0], [4.0, 1.0]])
U, S = np.array([1.0, 2.0]), np.array([1.0, -2.0])
assert np.allclose(A @ U, 3 * U) and np.allclose(A @ S, -S)
U, S = U / np.linalg.norm(U), S / np.linalg.norm(S)
R = 2.4
OFFSETS = tuple(r ** 4 / 2.9 ** 3 for r in (0.45, 0.8, 1.15, 1.5, 1.85))
ALT = ("Curves in the plane that come in along one straight line through the origin and bend away along a second "
       "straight line. The two lines are highlighted, with arrows pointing out on one and in on the other.")


@figure("a1-dynamics-opening", size=(3.6, 3.0), alt=ALT)
def dynamics_opening(c):
    frame(c, R)
    lines = eigenlines(c, A)
    assert sorted(round(lam) for lam, _ in lines) == [-1, 3]
    for side in (1, -1):
        for e in OFFSETS:
            for sgn in (1, -1):
                orbit(c, A, side * 2.9 * S + sgn * e * U, 0.0, 4.0, R, at=0.55)
        c.arrow(tuple(side * 1.2 * U), tuple(side * 1.75 * U), color="accent", width=style.CURVE)
        c.arrow(tuple(side * 1.9 * S), tuple(side * 1.3 * S), color="accent", width=style.CURVE)
    c.label(tuple(1.9 * U), r"e^{3t}", pos="right", color="accent", size="footnotesize", halo=True)
    c.label(tuple(-1.9 * S), r"e^{-t}", pos="left", color="accent", size="footnotesize", halo=True)
    end = flow(A, 2.9 * S + 0.15 * U, np.array([0.0, 1.0]))
    assert np.linalg.norm(end[1]) < 2.9
