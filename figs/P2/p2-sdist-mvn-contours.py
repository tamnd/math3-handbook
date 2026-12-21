"""P2, Chapter 2, fig:sdist-mvn-contours (02-sdist-mvn.md). Contours of normal densities.

The method: for Sigma = I, diag(2, 0.5) and [[1, 0.8], [0.8, 1]], the program takes the eigen decomposition
Sigma = V diag(lambda) V^T and draws the ellipses x = c V diag(sqrt(lambda)) (cos t, sin t) for c = 1, 2, 3, where the
quadratic form x^T Sigma^{-1} x equals c^2 = 1, 4, 9 (checked at each point). The segments are sqrt(lambda_i) v_i. It
checks the eigenvalues 1.8 and 0.2 of the third matrix.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

SIGMAS = [np.eye(2), np.diag([2.0, 0.5]), np.array([[1.0, 0.8], [0.8, 1.0]])]
T = np.linspace(0, 2 * math.pi, 145)
U = np.column_stack([np.cos(T), np.sin(T)])
lam3 = np.linalg.eigvalsh(SIGMAS[2])
assert np.allclose(sorted(lam3), [0.2, 1.8])


def ellipses(s):
    lam, v = np.linalg.eigh(s)
    out = []
    for c in (1, 2, 3):
        e = c * U @ np.diag(np.sqrt(lam)) @ v.T
        q = np.einsum("ij,jk,ik->i", e, np.linalg.inv(s), e)
        assert np.allclose(q, c * c)
        out.append(e)
    return out, [math.sqrt(l) * v[:, i] for i, l in enumerate(lam)]


ALT = ("Three panels of nested contours at three levels. Left: three circles of radius 1, 2 and 3. Middle: three "
       "ellipses wide along the horizontal axis. Right: three thin ellipses tilted along the diagonal, with their "
       "long axis on the line x_2 = x_1.")
NAMES = [r"$\Sigma = I$", r"$\Sigma = \mathrm{diag}(2, 0.5)$", r"$\rho = 0.8$"]


@figure("p2-sdist-mvn-contours", size=(FULL, 1.9), panels=3, aspect="equal", alt=ALT)
def contours(*cs):
    for c, s, name, xmax in zip(cs, SIGMAS, NAMES, (4.5, 5.3, 4.5)):   # panel (b) is wider: room for x_1 past the outer ellipse
        c.axes(-4.5, xmax, -4.5, 4.5, xlabel="x_1", ylabel="x_2", xticks=[-2, 2], yticks=[-2, 2], halo=True)
        es, axes = ellipses(s)
        for e, w in zip(es, (1.2, 0.8, 0.5)):
            c.curve(list(e), color="series1", width=w)
        for v in axes:
            c.segment((0, 0), tuple(v), color="series2", width=0.8)
        c.caption = name
