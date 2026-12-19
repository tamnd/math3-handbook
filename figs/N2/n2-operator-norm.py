"""N2, Chapter 1, fig:rn-operator-norm.

The shear S = [[1, 1], [0, 1]] maps the unit circle (a) to an ellipse (b). The longest radius S u has the length
|S| = (1 + sqrt 5)/2, the shortest the length 1/|S|.

The method: the program finds u as the top eigenvector of S^T S, checks that |S u| is the golden ratio, that the
largest and smallest |S x| over 3600 points of the circle are |S| and 1/|S|, and that det S = 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

S = np.array([[1.0, 1.0], [0.0, 1.0]])
PHI = (1 + math.sqrt(5)) / 2
w, V = np.linalg.eigh(S.T @ S)
U = V[:, 1] * np.sign(V[0, 1])             # the unit vector that S stretches most, in the first quadrant
W = V[:, 0] * np.sign(V[0, 0])
assert abs(np.linalg.norm(S @ U) - PHI) < 1e-12 and abs(np.linalg.norm(S @ W) - 1 / PHI) < 1e-12
T = np.linspace(0, 2 * math.pi, 3601)
L = [np.linalg.norm(S @ (math.cos(t), math.sin(t))) for t in T]
assert abs(max(L) - PHI) < 1e-6 and abs(min(L) - 1 / PHI) < 1e-6
assert abs(np.linalg.det(S) - 1) < 1e-12
CIRCLE = [(math.cos(t), math.sin(t)) for t in T[::25]]
ELLIPSE = [tuple(S @ p) for p in CIRCLE]
R = 1.85
ALT = ("Two panels with axes. On the left, the unit circle with a unit vector u at an angle of about 58 degrees, and a shorter grey unit vector w at a right angle to it. On "
       "the right, the image of the circle under the shear S, a tilted ellipse. The arrow S u is its longest radius, "
       "of length about 1.618. A second arrow, at a right angle to it, is the shortest radius, of length about "
       "0.618.")


def frame(c):
    c.view(-R, R, -1.5, 1.5)
    c.arrow((-R, 0), (R, 0), color="muted", width=0.5)
    c.arrow((0, -1.5), (0, 1.5), color="muted", width=0.5)


@figure("n2-operator-norm", size=(FULL * 0.85, 1.95), panels=2, alt=ALT)
def operator_norm(a, b):
    frame(a)
    a.path(CIRCLE, color="ink", width=1.2, closed=True)
    a.arrow((0, 0), U, color="accent", width=1.2, label=r"\mathbf{u}", pos="above right")
    a.arrow((0, 0), W, color="muted", width=0.8, label=r"\mathbf{w}", pos="below left", at=0.6)
    frame(b)
    b.path(CIRCLE, color="muted", width=0.4, closed=True, dash="dashed")
    b.path(ELLIPSE, color="ink", width=1.2, closed=True)
    b.arrow((0, 0), S @ U, color="accent", width=1.2, label=r"S\mathbf{u}", pos="above right")
    b.arrow((0, 0), S @ W, color="muted", width=0.8, label=r"S\mathbf{w}", pos="right", at=0.5)
    b.right_angle((0, 0), S @ U, S @ W)
    b.label(0.5 * S @ U, "1.618", pos="above left", color="accent", size="small")
    a.caption = "the unit circle"
    b.caption = "its image under $S$"
