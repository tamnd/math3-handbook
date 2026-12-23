"""N12, Chapter 3, fig:spbd-quadrature. Gauss nodes from the Lanczos process for -Delta and delta_0.

The program runs the Lanczos process with full reorthogonalization for the matrix of -Delta on {-N-1, ..., N+1} and
x = delta_0, for N = 5, 10 and 20 steps, and takes the eigenvalues and squared first eigenvector components of the
Jacobi matrix J_N. It checks alpha = 2, beta_1 = sqrt 2 and beta_j = 1 for j >= 2, the nodes 2 - 2 cos((2k + 1) pi /
2N) and the weights 1/N of the Gauss-Chebyshev rule, and that the rule integrates lambda^k exactly against the arcsine
law, with moments binom(2k, k), for k < 2N. The density on top is drawn on [0.17, 3.83], so it stops near height 0.39.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def lanczos(n):
    size = 2 * n + 3
    a = 2 * np.eye(size) - np.eye(size, k=1) - np.eye(size, k=-1)
    q = np.zeros((size, n))
    q[n + 1, 0] = 1.0
    al, be = [], []
    for j in range(n):
        w = a @ q[:, j]
        al.append(q[:, j] @ w)
        for _ in range(2):
            w -= q[:, : j + 1] @ (q[:, : j + 1].T @ w)
        if j < n - 1:
            be.append(np.linalg.norm(w))
            q[:, j + 1] = w / be[-1]
    return np.array(al), np.array(be)


RULES = {}
for n in (5, 10, 20):
    al, be = lanczos(n)
    assert np.allclose(al, 2, atol=1e-12)
    assert abs(be[0] - math.sqrt(2)) < 1e-12 and np.allclose(be[1:], 1, atol=1e-12)
    j = np.diag(al) + np.diag(be, 1) + np.diag(be, -1)
    lam, v = np.linalg.eigh(j)
    w = v[0, :] ** 2
    k = np.arange(n)
    assert np.allclose(np.sort(lam), np.sort(2 - 2 * np.cos((2 * k + 1) * math.pi / (2 * n))), atol=1e-12)
    assert np.allclose(w, 1 / n, atol=1e-12)
    for p in range(2 * n):
        assert abs((w * lam ** p).sum() / math.comb(2 * p, p) - 1) < 1e-11, (n, p)
    RULES[n] = lam

YMAX = 0.65
ROWS = {5: -0.25, 10: -0.5, 20: -0.75}
ALT = ("On top, the U-shaped arcsine density on [0, 4]. Below it three rows of dots, for N = 5, 10 and 20: the Gauss "
       "nodes, symmetric about 2 and denser near 0 and 4 than in the middle, with more dots in each lower row.")


@figure("n12-spbd-quadrature", size=(FULL * 0.9, 2.3), aspect="auto", alt=ALT)
def quadrature(c):
    c.axes(0, 4, 0, YMAX, xlabel=r"\lambda", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5], over=0.15)
    c.function(lambda x: 1 / (math.pi * math.sqrt(x * (4 - x))), 0.17, 3.83, n=300, color="accent")
    for n, y in ROWS.items():
        c.path([(0, y), (4, y)], color="light", width=0.4)
        for lam in RULES[n]:
            c.point((float(lam), y), color="accent", r=1.5)
        c.label((4.05, y), f"N = {n}", pos="right", size="scriptsize", math=True)
