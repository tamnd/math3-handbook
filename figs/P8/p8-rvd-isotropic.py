"""P8, Chapter 2, fig:rvd-isotropic. A cloud with a matrix of second moments and the same cloud after whitening.

Sigma has the rows (4, 1.5) and (1.5, 1). Panel (a) draws 400 points Sigma^(1/2) z with a fixed seed, the ellipse
x^T Sigma^(-1) x = 1 and its half axes, which are eigenvectors times the roots of the eigenvalues. Panel (b) draws the
points after the map Sigma^(-1/2), with the unit circle. The program checks that the map takes the ellipse to the unit
circle.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

SIGMA = np.array([[4.0, 1.5], [1.5, 1.0]])
LAM, V = np.linalg.eigh(SIGMA)
ROOT = V @ np.diag(np.sqrt(LAM)) @ V.T
INV = np.linalg.inv(ROOT)
assert np.allclose(INV @ SIGMA @ INV, np.eye(2))

rng = np.random.default_rng(4)
Z = rng.standard_normal((400, 2))
X = Z @ ROOT
assert np.all(np.abs(X) < (6.4, 3.7)) and np.all(np.abs(Z) < 3.7)
T = np.linspace(0, 2 * math.pi, 181)
CIRCLE = np.stack([np.cos(T), np.sin(T)], axis=1)
ELLIPSE = CIRCLE @ ROOT
assert np.allclose(np.einsum("ij,jk,ik->i", ELLIPSE, np.linalg.inv(SIGMA), ELLIPSE), 1)
assert np.allclose(np.linalg.norm(ELLIPSE @ INV, axis=1), 1)

ALT = ("Two panels with the same 400 points. (a) A long cloud that rises to the right, with an ellipse and its two "
       "half axes. (b) The cloud after the linear map: it is round, and the ellipse is now the unit circle.")


@figure("p8-rvd-isotropic", size=(FULL, 1.75), panels=2, alt=ALT)
def isotropic(a, b):
    for c, pts, loop in ((a, X, ELLIPSE), (b, X @ INV, CIRCLE)):
        c.view(-6.5, 6.5, -3.8, 3.8)
        c.segment((-6.5, 0), (6.5, 0), color="muted", width=0.5)
        c.segment((0, -3.8), (0, 3.8), color="muted", width=0.5)
        for p in pts:
            c.point(p, color="muted", r=0.55)
        c.curve([tuple(p) for p in loop], color="accent", width=1.2)
    for lam, v in zip(LAM, V.T):
        a.arrow((0, 0), tuple(math.sqrt(lam) * v * (1 if v[1] > 0 else -1)), color="accent", width=1.0)
    a.caption = "$X$"
    b.caption = r"$\Sigma^{-1/2} X$"
