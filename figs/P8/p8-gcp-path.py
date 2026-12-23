"""P8, Chapter 8, fig:gcp-path. The path between two Gaussian vectors in the plane.

The program draws 300 samples of independent Gaussian vectors X and Y with the correlations 0.9 and -0.6 and a fixed
seed, and shows sqrt(u) X + sqrt(1-u) Y for four values of u. The ellipse is the curve <z, S^-1 z> = 4 for the
covariance matrix S. The program checks S and the share of samples inside, which has the mean 1 - e^-2 = 0.865.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

SX, SY = np.array([[1, 0.9], [0.9, 1]]), np.array([[1, -0.6], [-0.6, 1]])
rng = np.random.default_rng(8)
X = rng.standard_normal((300, 2)) @ np.linalg.cholesky(SX).T
Y = rng.standard_normal((300, 2)) @ np.linalg.cholesky(SY).T
STEPS = []
for u, name in ((0, "0"), (1 / 3, r"\frac13"), (2 / 3, r"\frac23"), (1, "1")):
    z = math.sqrt(u) * X + math.sqrt(1 - u) * Y
    s = u * SX + (1 - u) * SY
    assert np.allclose(np.cov(z.T, bias=True), s, atol=0.2)
    inside = np.einsum("ij,jk,ik->i", z, np.linalg.inv(s), z) <= 4
    assert abs(inside.mean() - (1 - math.exp(-2))) < 0.06
    assert abs(z).max() < 3.3
    STEPS.append((name, z, np.linalg.cholesky(s)))

ALT = ("Four clouds of points with an ellipse each. For u = 0 the ellipse is long from the upper left to the lower "
       "right. For u = 1/3 and 2/3 it is rounder, and for u = 1 it is long from the lower left to the upper right.")


@figure("p8-gcp-path", size=(FULL, 1.55), panels=4, alt=ALT)
def path(*panels):
    for c, (name, z, root) in zip(panels, STEPS):
        c.scatter([tuple(p) for p in z], color="muted", r=0.45)
        c.curve([tuple(2 * root @ (math.cos(t), math.sin(t))) for t in np.linspace(0, 2 * math.pi, 121)],
                color="accent", width=1.1)
        c.point((-3.3, -3.3), color="muted", r=0.01)
        c.point((3.3, 3.3), color="muted", r=0.01)
        c.caption = f"$u = {name}$"
