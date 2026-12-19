"""A2, Chapter 10, fig:form-hermitian-cone. The real symmetric 2 by 2 matrices and the cone of singular ones.

The matrix X = [[t + x, y], [y, t - x]] is the point (x, y, t) of space, and det X = t^2 - x^2 - y^2. The cone
t^2 = x^2 + y^2 holds the singular matrices. Inside the upper half the matrix is positive definite, inside the
lower half it is negative definite, and outside the cone its signature is (1, 1). The method: the program checks
det X = t^2 - x^2 - y^2 and the signature from numpy's eigenvalues at one point of each region.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure


def X(x, y, t):
    return np.array([[t + x, y], [y, t - x]])


def sig(p):
    ev = np.linalg.eigvalsh(X(*p))
    return int((ev > 1e-9).sum()), int((ev < -1e-9).sum())


rng = np.random.default_rng(1)
for x, y, t in rng.normal(size=(50, 3)):
    assert abs(np.linalg.det(X(x, y, t)) - (t * t - x * x - y * y)) < 1e-9
assert sig((0.2, 0.1, 1.0)) == (2, 0) and sig((0.2, 0.1, -1.0)) == (0, 2) and sig((1.0, 0.5, 0.3)) == (1, 1)
assert sig((0.6, 0.8, 1.0)) == (1, 0)

H, N = 1.0, 36

ALT = ("A double cone about a vertical axis, with its tip at the origin. The upper half is coloured and labelled "
       "(2, 0), the lower half is grey and labelled (0, 2). A label (1, 1) sits outside the cone, to the side.")


@figure("a2-form-hermitian-cone", size=(HALF + 0.6, 2.8), view=(-60, 18), alt=ALT)
def cone(c):
    ang = [2 * math.pi * k / N for k in range(N + 1)]
    for sgn, col, k in ((1, "accent", 0.8), (-1, "muted", 0.75)):
        for i in range(N):
            a0, a1 = ang[i], ang[i + 1]
            c.polygon3([(0, 0, 0), (H * math.cos(a0), H * math.sin(a0), sgn * H),
                        (H * math.cos(a1), H * math.sin(a1), sgn * H)], fill=col, k=k, opacity=0.6, edge=None)
        for i in range(N):
            a0, a1 = ang[i], ang[i + 1]
            c.segment3((H * math.cos(a0), H * math.sin(a0), sgn * H), (H * math.cos(a1), H * math.sin(a1), sgn * H),
                       color="muted", width=0.4)
    c.axes3(length=(1.5, 1.5, 1.45), labels=("x", "y", "t"))
    c.segment3((0, 0, -1.3), (0, 0, 0), color="muted", width=0.4, dash="dashed")
    # The labels of the two cones sit right of the t axis, below the rim of the upper cone.
    c.label((0, 0, 0.5), "(2, 0)", pos="right", size="small")
    c.label((0, 0, -0.5), "(0, 2)", pos="right", size="small")
    c.label((-1.0, -1.0, 0.0), "(1, 1)", pos="center", size="small")
