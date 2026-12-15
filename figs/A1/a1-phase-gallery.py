"""A1, Chapter 9, fig:phase-gallery. The four kinds of phase portrait of x' = A x.

(a) The saddle [[1, 1], [4, 1]], eigenvalues 3 and -1. (b) The node [[-2, 1], [1, -2]], eigenvalues -1 and -3 with
the eigenvectors (1, 1) and (1, -1). (c) The spiral [[-1, -4], [1, -1]], eigenvalues -1 +- 2i. (d) The center
[[0, 1], [-4, 0]], eigenvalues +- 2i, whose solutions are the ellipses 4x^2 + y^2 = const. The method: the program
computes each solution from the eigenvectors (complex ones allowed) and checks it against the series of e^{tA};
it asserts the eigenvalues, that the node solutions end along (1, 1), and that the center solutions are closed.
"""

import math

import numpy as np

from c9kit import eigenlines, flow, frame, orbit

from mhb.figlib import FULL, figure

SADDLE = np.array([[1.0, 1.0], [4.0, 1.0]])
NODE = np.array([[-2.0, 1.0], [1.0, -2.0]])
SPIRAL = np.array([[-1.0, -4.0], [1.0, -1.0]])
CENTER = np.array([[0.0, 1.0], [-4.0, 0.0]])
EIG = {"saddle": (SADDLE, [-1, 3]), "node": (NODE, [-3, -1]), "spiral": (SPIRAL, [-1 - 2j, -1 + 2j]),
       "center": (CENTER, [-2j, 2j])}
for M, want in EIG.values():
    got = sorted(np.linalg.eigvals(M), key=lambda z: (z.real, z.imag))
    assert np.allclose(got, want)
R = 2.0
late = flow(NODE, (1.9, -0.3), np.array([0.0, 4.0]))[1]
assert abs(abs(late @ np.array([1, 1])) / np.linalg.norm(late) / math.sqrt(2) - 1) < 1e-4
loop = flow(CENTER, (0.9, 0.0), np.array([0.0, math.pi]))
assert np.allclose(loop[0], loop[1])
ALT = ("Four phase portraits side by side: a saddle with curves bending away from one line, a node with curves "
       "running into the origin, a spiral winding into the origin, and a center with closed ellipses.")


@figure("a1-phase-gallery", size=(FULL, 1.6), panels=4, alt=ALT)
def phase_gallery(a, b, c, d):
    frame(a, R)
    eigenlines(a, SADDLE)
    s = np.array([1.0, -2.0]) / math.sqrt(5)
    u = np.array([1.0, 2.0]) / math.sqrt(5)
    for side in (1, -1):
        for e in (r ** 4 / 2.5 ** 3 for r in (0.45, 0.9, 1.35)):
            for sgn in (1, -1):
                orbit(a, SADDLE, side * 2.5 * s + sgn * e * u, 0.0, 4.0, R, at=0.55)
    a.caption = "saddle"
    frame(b, R)
    eigenlines(b, NODE)
    for k in range(12):
        t = 2 * math.pi * (k + 0.5) / 12
        orbit(b, NODE, (2.6 * math.cos(t), 2.6 * math.sin(t)), 0.0, 6.0, R, at=0.35)
    b.caption = "node"
    frame(c, R)
    for k in range(3):
        t = 2 * math.pi * k / 3 + 0.3
        orbit(c, SPIRAL, (5.5 * math.cos(t), 5.5 * math.sin(t)), 0.0, 6.0, R, n=1200, at=0.15)
    c.caption = "spiral"
    frame(d, R)
    for r in (0.3, 0.6, 0.9):
        orbit(d, CENTER, (r, 0.0), 0.0, math.pi, R, at=0.25)
    d.caption = "center"
