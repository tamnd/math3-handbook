"""P8, Chapter 11, fig:aps-components. The first component of a cloud with two groups.

The points are e u + g with u = (2, 1), a random sign e and a standard Gaussian vector g. The program draws 200 points with
a fixed seed, the first eigenvector v of the mean of the matrices x x^T, the direction of u and the line that is
orthogonal to v. It checks that all points are inside the frame and that v is within 4 degrees of u.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

W, H = 5.6, 4.6
rng = np.random.default_rng(3)
U = np.array([2.0, 1.0])
SIGN = rng.integers(0, 2, 200) * 2 - 1
X = SIGN[:, None] * U + rng.standard_normal((200, 2))
assert np.abs(X[:, 0]).max() < W and np.abs(X[:, 1]).max() < H
V = np.linalg.eigh(X.T @ X / 200)[1][:, 1]
ANGLE = math.degrees(math.acos(abs(V @ U) / np.linalg.norm(U)))
print("angle", ANGLE, "wrong", int((np.sign(X @ V) != SIGN * np.sign(V @ U)).sum()))
assert 1 < ANGLE < 4

ALT = ("A cloud of dots that is longer in one direction. Most filled dots are at the upper right and most open dots at the lower left. "
       "A solid and a dashed line go through the origin along the cloud with a small angle between them. A dotted line across the cloud "
       "separates most of the filled dots from the open ones.")


@figure("p8-aps-components", size=(0.6 * FULL, 2.4), alt=ALT)
def components(c):
    c.view(-W, W, -H, H)
    for p, s in zip(X, SIGN):
        c.point((float(p[0]), float(p[1])), color="ink", hollow=bool(s < 0), r=1.2)
    c.line((0, 0), (float(V[0]), float(V[1])), color="accent", width=1.2)
    c.line((0, 0), (2, 1), color="ink", width=0.9, dash="dashed")
    c.line((0, 0), (float(-V[1]), float(V[0])), color="accent", width=1.0, dash="dotted")
