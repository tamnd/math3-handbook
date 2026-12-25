"""Helpers for the pictures of monoids, comonoids and Hopf algebras in F14 Monoidal Categories.

A picture is read from top to bottom. A dot where two strands meet is a product, a dot where a strand splits is a
coproduct, and a ring at the end of a strand is a unit or a counit. `run` gives the value of a picture on a basis vector
of a finite-dimensional algebra, so that a program can check the equation that it draws. A picture is then a list of
layers (i, op): the operation op with i strands on its left.
"""

from __future__ import annotations

from itertools import product

from _strings14 import strand, turn

R = 2.7                                                # the size of the dots and rings, in points
LAP = 0.03                                             # a turn overlaps the strands at its ends, so no gap shows


class Algebra:
    """Structure maps on a basis: mul(a, b), co(a) and anti(a) are dicts from basis words to coefficients."""

    def __init__(self, basis, one, mul, co, eps, anti=None):
        self.basis, self.one, self.mul, self.co, self.eps, self.anti = basis, one, mul, co, eps, anti


def run(alg, layers, word):
    """The value of the picture on the tensor product of the basis vectors in word, as a dict without zeros."""
    vec = {tuple(word): 1}
    for i, op in layers:
        new = {}
        for w, k in vec.items():
            if op == "mu":
                n, out = 2, {(b,): v for b, v in alg.mul(w[i], w[i + 1]).items()}
            elif op == "eta":
                n, out = 0, {(b,): v for b, v in alg.one.items()}
            elif op == "Delta":
                n, out = 1, alg.co(w[i])
            elif op == "eps":
                n, out = 1, {(): alg.eps(w[i])}
            elif op == "S":
                n, out = 1, {(b,): v for b, v in alg.anti(w[i]).items()}
            else:
                n, out = 2, {(w[i + 1], w[i]): 1}
                assert op == "sigma"
            for m, v in out.items():
                u = w[:i] + tuple(m) + w[i + n:]
                new[u] = new.get(u, 0) + k * v
        vec = new
    return {w: k for w, k in vec.items() if k}


def equal(alg, n, *pictures):
    """Are the pictures with n strands above equal as linear maps?"""
    return all(run(alg, pictures[0], w) == run(alg, q, w) for w in product(alg.basis, repeat=n) for q in pictures[1:])


def sweedler() -> Algebra:
    """Sweedler's algebra with the basis x^i g^j, written (i, j), with g^2 = 1, x^2 = 0 and gx = -xg."""
    def mul(a, b):
        return {} if a[0] + b[0] > 1 else {(a[0] + b[0], (a[1] + b[1]) % 2): (-1) ** (a[1] * b[0])}

    def co(a):
        i, j = a
        if i == 0:
            return {((0, j), (0, j)): 1}
        return {((0, j), (1, j)): 1, ((1, j), (0, (1 + j) % 2)): 1}       # (1 (x) x + x (x) g)(g^j (x) g^j)

    def anti(a):                                       # S(x g^j) = g^(-j) S(x) = -g^j x g = (-1)^(j + 1) x g^(j + 1)
        i, j = a
        return {(0, j): 1} if i == 0 else {(1, (j + 1) % 2): (-1) ** (j + 1)}

    return Algebra([(0, 0), (0, 1), (1, 0), (1, 1)], {(0, 0): 1}, mul, co, lambda a: int(a[0] == 0), anti)


def matrices(n: int) -> Algebra:
    """The n x n matrices with the product of matrices, the coproduct of the matrix coalgebra and the trace."""
    r = range(n)
    return Algebra([(i, j) for i in r for j in r], {(i, i): 1 for i in r},
                   lambda a, b: {(a[0], b[1]): 1} if a[1] == b[0] else {},
                   lambda a: {((a[0], k), (k, a[1])): 1 for k in r}, lambda a: int(a[0] == a[1]))


def dot(c, p):
    c.point(p, color="accent", r=R)


def ring(c, p):
    c.point(p, color="accent", hollow=True, r=R)


def mul(c, x0: float, x1: float, y: float, h: float = 0.4):
    """A product: strands from (x0, y) and (x1, y) meet at a dot. Returns the place of the dot."""
    strand(c, [(x0, y + LAP)] + turn(x0, x1, y, -h) + [(x1, y + LAP)])
    p = ((x0 + x1) / 2, y - h)
    dot(c, p)
    return p


def comul(c, x0: float, x1: float, y: float, h: float = 0.4):
    """A coproduct: a strand splits at a dot and goes on at (x0, y) and (x1, y). Returns the place of the dot."""
    strand(c, [(x0, y - LAP)] + turn(x0, x1, y, h) + [(x1, y - LAP)])
    p = ((x0 + x1) / 2, y + h)
    dot(c, p)
    return p
