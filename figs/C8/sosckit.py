"""Shared code of the figures of C8, Chapter 4 (small oscillations). It draws no figure.

modes(T, U) follows alg:sosc-normal-modes: it reduces U s = lambda T s with the Cholesky factor of T, and returns
the numbers lambda in increasing order and the shapes s_k as rows, with s_j . T s_k = delta_jk.
"""

import numpy as np


def modes(T, U):
    T, U = np.asarray(T, float), np.asarray(U, float)
    C = np.linalg.cholesky(T)
    A = np.linalg.solve(C, np.linalg.solve(C, U).T)
    lam, X = np.linalg.eigh((A + A.T) / 2)
    S = np.linalg.solve(C.T, X).T
    assert np.max(np.abs(S @ T @ S.T - np.eye(len(T)))) < 1e-12
    assert np.max(np.abs(S @ U @ S.T - np.diag(lam))) < 1e-12
    return lam, S


def chain(n):
    """The matrices of n equal masses between two walls, with k = m = 1."""
    return np.eye(n), 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)


DOUBLE = ([[2, 1], [1, 1]], [[2, 0], [0, 1]])


def trace(a, period=2 * np.pi, n=2000):
    """The trace of the monodromy matrix of x'' = -a(t) x by the classical Runge-Kutta method. a may return an array."""
    h = period / n
    a0 = np.asarray(a(0.0), float)
    x = np.stack([np.ones_like(a0), np.zeros_like(a0)])
    v = np.stack([np.zeros_like(a0), np.ones_like(a0)])
    for i in range(n):
        t = i * h
        p, q, r = a(t), a(t + h / 2), a(t + h)
        x1, v1 = v, -p * x
        x2, v2 = v + h / 2 * v1, -q * (x + h / 2 * x1)
        x3, v3 = v + h / 2 * v2, -q * (x + h / 2 * x2)
        x4, v4 = v + h * v3, -r * (x + h * x3)
        x = x + h / 6 * (x1 + 2 * x2 + 2 * x3 + x4)
        v = v + h / 6 * (v1 + 2 * v2 + 2 * v3 + v4)
    return x[0] + v[1]
