"""Shared drawing for the figures of A1, Chapter 13 (no figure here): a checked singular value decomposition, the
unit circle and its images, and the grey picture of Section 13.7 (the same formula as the Go test
examples/A1/svd/svd_test.go and the file examples/A1/svd/testdata/picture.pgm).
"""

import math

import numpy as np

from mhb.figlib import style


def svd_checked(A):
    """The singular values (largest first) and the matrices U, V of the thin SVD of A, checked: A = U diag(s) V^T,
    U^T U = I and V^T V = I. A fixed sign: the last nonzero entry of each column of V is positive, and u_k = A v_k /
    s_k."""
    A = np.asarray(A, float)
    U, s, Vt = np.linalg.svd(A, full_matrices=False)
    V = Vt.T.copy()
    for k in range(V.shape[1]):
        j = next(i for i in reversed(range(V.shape[0])) if abs(V[i, k]) > 1e-9)
        if V[j, k] < 0:
            V[:, k] = -V[:, k]
            U[:, k] = -U[:, k]
    assert np.allclose(U @ np.diag(s) @ V.T, A)
    assert np.allclose(U.T @ U, np.eye(len(s))) and np.allclose(V.T @ V, np.eye(len(s)))
    assert all(s[k] >= s[k + 1] for k in range(len(s) - 1))
    return s, U, V


def circle_pts(n=200, r=1.0):
    t = np.linspace(0, 2 * math.pi, n + 1)
    return np.stack([r * np.cos(t), r * np.sin(t)], axis=1)


def image(M, pts):
    M = np.asarray(M, float)
    return [tuple(M @ np.asarray(p, float)) for p in pts]


def axes2(c, r, color="muted"):
    c.segment((-r, 0), (r, 0), color=color, width=style.AXIS)
    c.segment((0, -r), (0, r), color=color, width=style.AXIS)


def pixel(i, j):
    """The grey value (0 black, 255 white) of the 128 x 128 picture at row i, column j: a house, a tree, the sun
    and a striped field under a sky that darkens downward."""
    v = 150 + (70 * i) // 90
    if (i - 26) ** 2 + (j - 98) ** 2 <= 13 * 13:
        v = 250
    h = 88 - (j * (127 - j)) // 512
    if i >= h:
        v = 70 + (i - h) // 2
        if (i // 3) % 2 == 0:
            v += 18
    if 60 <= i < 100 and 14 <= j < 56:
        v = 205
    if 34 <= i < 60 and abs(2 * j - 69) <= 2 * (i - 34) + 4:
        v = 55
    if 76 <= i < 100 and 28 <= j < 38:
        v = 35
    if 68 <= i < 80 and 42 <= j < 51:
        v = 120
    if 74 <= i < 104 and 98 <= j < 104:
        v = 45
    if (i - 62) ** 2 + (j - 101) ** 2 <= 17 * 17:
        v = 75 + 30 * ((i * 7 + j * 3) % 5 == 0)
    return v


def picture():
    """The picture as a 128 x 128 matrix of floats."""
    return np.array([[pixel(i, j) for j in range(128)] for i in range(128)], float)
