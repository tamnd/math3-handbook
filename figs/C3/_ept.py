"""C3, helpers of the figure programs of Chapter 6. They follow the Go functions of examples/C3/pspec: the Jordan
block and the Grcar matrix, the smallest singular value of z I - A, the pseudospectra on a grid (by full SVDs here,
where the Go program uses the Schur form and inverse iteration), the boundary of the field of values by rotation,
the condition numbers of the eigenvalues from the left and right eigenvectors, and the Kreiss constant on circles
outside the unit disc."""

import math

import numpy as np

from _arn import lcg
from _gmr import contours


def jordan(n, lam=0.0):
    """The Jordan block of order n with eigenvalue lam: lam on the diagonal, ones above it."""
    return lam * np.eye(n) + np.diag(np.ones(n - 1), 1)


def grcar(n):
    """The Grcar matrix of order n: -1 below the diagonal, 1 on the diagonal and on the three diagonals above it."""
    return np.eye(n) - np.diag(np.ones(n - 1), -1) + sum(np.diag(np.ones(n - k), k) for k in (1, 2, 3))


def lcg_matrix(m, n, seed):
    """An m by n matrix filled row by row from the generator lcg of examples/C3/krylov."""
    return lcg(m * n, seed).reshape(m, n)


def smin(A, z):
    """The smallest singular value of z I - A."""
    return np.linalg.svd(z * np.eye(len(A)) - A, compute_uv=False)[-1]


def pseudo_lines(A, xs, ys, levels):
    """The boundaries of the eps-pseudospectra for eps = 10^level, as polylines, and the grid of log10 sigma_min."""
    F = np.array([[math.log10(max(smin(A, x + 1j * y), 1e-300)) for x in xs] for y in ys])
    return {e: contours(xs, ys, F, e) for e in levels}, F


def radius(n, eps):
    """The radius of the eps-pseudospectrum of the Jordan block of order n, a disc about 0: the r in (0, 1) with
    sigma_min(r I - J) = eps, by bisection on log r."""
    J = jordan(n)
    lo, hi = 1e-6, 1.0
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        if smin(J, mid) < eps:
            lo = mid
        else:
            hi = mid
    return math.sqrt(lo * hi)


def field_boundary(A, m=180):
    """The boundary points x^H A x of the field of values, where x is a unit eigenvector of the largest eigenvalue
    of the Hermitian part of e^{i theta} A, for theta = -2 pi k / m, k = 0, ..., m - 1. The points run
    counterclockwise, from the one with the largest real part."""
    pts = []
    for k in range(m):
        t = -2 * math.pi * k / m
        B = np.exp(1j * t) * A
        H = (B + B.conj().T) / 2
        w, X = np.linalg.eigh(H)
        x = X[:, -1]
        pts.append(complex(x.conj() @ A @ x))
    return pts


def eig_condition(A):
    """The eigenvalues of A and their condition numbers ||x|| ||y|| / |y^H x| from the right eigenvectors x (the
    columns of V) and the left ones y (the rows of V^{-1}, conjugated)."""
    lam, V = np.linalg.eig(A)
    W = np.linalg.inv(V)
    kap = np.array([np.linalg.norm(V[:, i]) * np.linalg.norm(W[i]) for i in range(len(lam))])
    return lam, kap


def kreiss(A, rs=None, m=360):
    """The Kreiss constant, the largest (|z| - 1) ||(z I - A)^{-1}|| over the circles |z| = r with r > 1, sampled
    at m points on each circle for the radii rs."""
    if rs is None:
        rs = 1 + np.logspace(-4, 1.5, 300)
    n = len(A)
    best = (0.0, None)
    for r in rs:
        for t in np.linspace(0, 2 * math.pi, m, endpoint=False):
            z = r * np.exp(1j * t)
            v = (r - 1) / np.linalg.svd(z * np.eye(n) - A, compute_uv=False)[-1]
            if v > best[0]:
                best = (v, z)
    return best
