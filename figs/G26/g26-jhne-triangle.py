"""G26, Chapter 9, fig:jhne-triangle. The inscribed circle of a regular triangle and its affine image.

The regular triangle P around the unit circle B has the contact points u_i at the angles -90, 30 and 150 degrees and
the corners -2u_i. The affine map T sends the corners of P to (0, 0), (4, 0) and (0, 3). The program checks that
T(B) is the ellipse 9X^2 + 12XY + 16Y^2 = 12 with X = x - 4/3 and Y = y - 1 of Section 9.1, and that T sends the
contact points to the middle points of the sides.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

ANG = np.radians([-90.0, 30.0, 150.0])
U = np.stack([np.cos(ANG), np.sin(ANG)], axis=1)          # contact points of P
P = -2 * U[[1, 2, 0]]                                      # corners at 90, 210 and 330 degrees
Q = np.array([[0.0, 3.0], [0.0, 0.0], [4.0, 0.0]])         # the images of the corners

# the affine map x -> M x + t with M P_k + t = Q_k
A = np.hstack([P, np.ones((3, 1))])
SOL = np.linalg.solve(A, Q)
M, TR = SOL[:2].T, SOL[2]


def T(x):
    return np.asarray(x) @ M.T + TR


assert np.allclose(T(P), Q)
s = np.linspace(0, 2 * math.pi, 400)
CIRC = np.stack([np.cos(s), np.sin(s)], axis=1)
ELL = T(CIRC)
X, Y = ELL[:, 0] - 4 / 3, ELL[:, 1] - 1
assert np.allclose(9 * X**2 + 12 * X * Y + 16 * Y**2, 12)
MID = np.array([(Q[k] + Q[(k + 1) % 3]) / 2 for k in range(3)])
TU = T(U)
assert all(np.min(np.linalg.norm(TU - m, axis=1)) < 1e-9 for m in MID)
assert np.allclose(np.linalg.norm(U, axis=1), 1)

ALT = ("Two panels. Left: an equilateral triangle with its inscribed unit circle, which touches the three sides at "
       "their middle points. Right: a right triangle with the corners (0, 0), (4, 0) and (0, 3). Inside it lies a "
       "tilted ellipse that touches each side at its middle point. The ellipse is the image of the circle.")


@figure("g26-jhne-triangle", size=(FULL, 2.4), panels=2, cols=2, alt=ALT)
def triangle(left, right):
    left.polygon(P, color="ink")
    left.region(CIRC, color="accent", edge="accent")
    left.points(U)
    left.label((0, 0), "B", pos="center")
    right.polygon(Q, color="ink")
    right.region(ELL, color="accent", edge="accent")
    right.points(MID)
    right.label((4 / 3, 1), "TB", pos="center")
    right.point(Q[1], "(0,0)", pos="below left")
    right.point(Q[2], "(4,0)", pos="below")
    right.point(Q[0], "(0,3)", pos="left")
