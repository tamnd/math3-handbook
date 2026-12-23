"""Shared by the pictures of G12, Chapter 10: lattices in the plane, and the product of the octonions."""

import itertools

import numpy as np


def points(basis, box):
    """The points of the lattice of the basis with |x| <= box[0] and |y| <= box[1]."""
    B = np.array(basis, float)
    out = []
    for m in itertools.product(range(-12, 13), repeat=len(B)):
        p = np.array(m) @ B
        if abs(p[0]) <= box[0] + 1e-9 and abs(p[1]) <= box[1] + 1e-9:
            out.append(tuple(np.round(p, 9) + 0.0))
    return sorted(set(out))


def draw(c, lattice, coroots, box, small, r=2.0):
    """The points of a lattice: filled if they are in the lattice small, open if not. Arrows to the coroots."""
    inside = set(points(small, box))
    P = points(lattice, box)
    assert inside <= set(P)
    for p in P:
        c.point(p, hollow=p not in inside, r=r)
    for v in coroots:
        v = np.array(v, float)
        assert tuple(v) in inside
        n = np.linalg.norm(v)
        c.path([0.1 * v / n, v * (1 - 0.1 / n)], color="accent", width=1.2, arrow="->")
    return P, inside


def conj(x):
    y = -np.array(x, float)
    y[0] = -y[0]
    return y


def mul(x, y):
    """The product of the reals, the complex numbers, the quaternions or the octonions, by doubling."""
    x, y = np.array(x, float), np.array(y, float)
    n = len(x) // 2
    if n == 0:
        return x * y
    a, b, c, d = x[:n], x[n:], y[:n], y[n:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
