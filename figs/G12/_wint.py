"""Shared by the pictures of G12, Chapter 9: the weights of SU(3) in the plane, and random unitary matrices."""

import numpy as np

from _mtor import PERM, flat

A1, A2 = np.array([1.0, -1.0, 0.0]), np.array([0.0, 1.0, -1.0])     # the base
W1, W2 = (2 * A1 + A2) / 3, (A1 + 2 * A2) / 3                         # the fundamental weights
RHO = W1 + W2
ROOTS = (A1, A2, A1 + A2)                                             # the positive roots
for i, a in enumerate((A1, A2)):
    assert np.allclose([w @ a for w in (W1, W2)], np.eye(2)[i])
assert np.allclose(RHO, A1 + A2) and np.allclose(sum(ROOTS) / 2, RHO)


def sign(p):
    """The sign of a permutation p of 0, 1, 2."""
    return round(np.linalg.det(np.eye(3)[p]))


def orbit(v):
    """The pairs (det w, w v) for the six elements w of the Weyl group."""
    return [(sign(p), v[p]) for p in PERM]


def lattice(r):
    """The points a omega_1 + b omega_2 of P with a length of at most r, as triples (a, b, point)."""
    n = int(3 * r) + 3
    pts = [(a, b, a * W1 + b * W2) for a in range(-n, n + 1) for b in range(-n, n + 1)]
    return [x for x in pts if np.linalg.norm(x[2]) <= r + 1e-9]


def random_unitary(rng, n):
    """A random matrix of U(n) with the Haar measure: Gram-Schmidt on a complex normal matrix."""
    z = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    q, r = np.linalg.qr(z)
    d = np.diagonal(r)
    q = q * (d / abs(d))
    assert np.allclose(q.conj().T @ q, np.eye(n))
    return q


__all__ = ["A1", "A2", "W1", "W2", "RHO", "ROOTS", "PERM", "flat", "sign", "orbit", "lattice", "random_unitary"]
