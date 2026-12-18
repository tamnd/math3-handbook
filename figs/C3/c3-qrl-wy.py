"""C3, Chapter 4, fig:qrl-wy. The compact WY form I - Y T Y^T of a product of b = 4 reflections of order 12.

The program builds four Householder vectors v_k with zeros in entries 1 to k - 1 and 1 in entry k (numpy's
default_rng(5) for the rest), with beta_k = 2 / (v_k^T v_k), forms T by the recurrence @eq:qrl-wy and checks
H_1 H_2 H_3 H_4 = I - Y T Y^T to 1e-14. It counts the stored numbers: 38 entries of Y below its diagonal and 10
entries of T on and above its diagonal, 48 in all against 144, and checks that Y T Y^T has no zero entry."""

import numpy as np

from _qrl import cells
from mhb.figlib import FULL, figure

M, B = 12, 4
rng = np.random.default_rng(5)
Y = np.zeros((M, B))
beta = []
for k in range(B):
    Y[k, k] = 1.0
    Y[k + 1:, k] = rng.standard_normal(M - k - 1)
    beta.append(2 / (Y[:, k] @ Y[:, k]))
T = np.array([[beta[0]]])
for k in range(1, B):
    top = -beta[k] * T @ Y[:, :k].T @ Y[:, k]
    T = np.block([[T, top[:, None]], [np.zeros((1, k)), np.array([[beta[k]]])]])
H = np.eye(M)
for k in range(B):
    H = H @ (np.eye(M) - beta[k] * np.outer(Y[:, k], Y[:, k]))
W = Y @ T @ Y.T
assert np.abs(H - (np.eye(M) - W)).max() < 1e-14
NY = sum(M - k - 1 for k in range(B))
NT = B * (B + 1) // 2
assert (NY, NT, NY + NT, M * M) == (38, 10, 48, 144)
assert np.all(W != 0) and np.allclose(np.tril(T, -1), 0)


def shade_y(i, j):
    if i == j:
        return ("ink", 0.35)
    return ("accent", 0.55) if i > j else None


ALT = ("Three grids drawn at one scale. On the left Y, 12 rows by 4 columns: dark cells on the diagonal, accent "
       "cells below it and open cells above it. In the middle T, 4 by 4, with accent cells on and above the "
       "diagonal and open cells below. On the right the product Y T Y transposed, 12 by 12, with every cell "
       "shaded.")


@figure("c3-qrl-wy", size=(FULL, 2.2), panels=3, ratios=(4, 4, 12), alt=ALT)
def wy(a, b, c):
    cells(a, M, B, shade_y)
    a.caption = "$Y$"
    cells(b, B, B, lambda i, j: ("accent", 0.55) if j >= i else None, y0=M - B)
    b.caption = "$T$"
    cells(c, M, M, lambda i, j: ("accent", 0.55))
    c.caption = r"$Y T Y^{\mathsf T}$"
