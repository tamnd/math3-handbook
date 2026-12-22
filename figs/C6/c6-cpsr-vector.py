"""C6, Chapter 10, fig:cpsr-vector. The running vector of length 256, its 64 measurements and two solutions.

The generator of examples/C6/sparse with the seed 2026 gives the vector and then the matrix. The program checks the
places of the 8 entries, that the solution of least 1-norm has an error below 10^-12, and that the solution of least
Euclidean norm has the relative error 0.906 and the largest entry 0.46.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


class Rand:
    """The splitmix64 generator of examples/C6/sparse, with many numbers at once."""

    def __init__(self, seed):
        self.s = seed

    def floats(self, n):
        z = np.arange(1, n + 1, dtype=np.uint64) * np.uint64(0x9E3779B97F4A7C15) + np.uint64(self.s)
        self.s = (self.s + n * 0x9E3779B97F4A7C15) % 2 ** 64
        z = (z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
        z = (z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
        return ((z ^ (z >> np.uint64(31))) >> np.uint64(11)).astype(float) / 2 ** 53

    def normals(self, n):
        f = self.floats(2 * n)
        return np.sqrt(-2 * np.log(1 - f[::2])) * np.cos(2 * np.pi * f[1::2])

    def matrix(self, m, n):
        return self.normals(m * n).reshape(n, m).T / math.sqrt(m)

    def sparse(self, n, k):
        x = np.zeros(n)
        while k > 0:
            j = int(self.floats(1)[0] * n)
            if x[j] != 0:
                continue
            x[j] = 1 + self.floats(1)[0]
            if self.floats(1)[0] < 0.5:
                x[j] = -x[j]
            k -= 1
        return x


def basis_pursuit(a, y):
    """The simplex method of examples/C6/sparse: it starts at the basis of the first m columns."""
    m, n = a.shape
    shift = 1e-7 * (1 + Rand(1).floats(m))
    t = np.linalg.solve(a[:, :m], np.hstack([a, y[:, None], (y + shift)[:, None]]))
    basis, sign = np.arange(m), np.where(t[:, -1] < 0, -1.0, 1.0)
    t *= sign[:, None]
    while True:
        price = t[:, :n].sum(axis=0)
        j = int(np.argmax(np.abs(price)))
        if abs(price[j]) <= 1 + 1e-9:
            break
        s = math.copysign(1, price[j])
        d = s * t[:, j]
        with np.errstate(divide="ignore", invalid="ignore"):
            i = int(np.argmin(np.where(d > 1e-9, t[:, -1] / d, np.inf)))
        row = t[i] / t[i, j]
        t -= np.outer(t[:, j], row)
        t[i], basis[i], sign[i] = s * row, j, s
    x = np.zeros(n)
    x[basis] = sign * t[:, n]
    return x


RNG = Rand(2026)
X = RNG.sparse(256, 8)
A = RNG.matrix(64, 256)
Y = A @ X
W = A.T @ np.linalg.solve(A @ A.T, Y)
Z = basis_pursuit(A, Y)
assert list(np.flatnonzero(X)) == [40, 58, 81, 98, 159, 166, 219, 243]
assert np.abs(Z - X).max() < 1e-12 and np.abs(X[X != 0]).min() > 1.22
assert round(float(np.linalg.norm(W - X) / np.linalg.norm(X)), 3) == 0.906 
assert round(float(np.abs(W).max()), 2) == 0.46

ALT = ("Four stem plots. The vector x has 8 long stems of sizes from 1.2 to 1.8 and is 0 elsewhere. The data are 64 "
       "irregular stems. The solution of least Euclidean norm has 256 short stems, none longer than 0.5. The solution "
       "of least 1-norm looks exactly like x.")


@figure("c6-cpsr-vector", size=(FULL * 0.95, 2.6), panels=4, cols=2, aspect="auto", alt=ALT)
def vector(a, b, c, d):
    parts = ((a, X, "x", "accent"), (b, Y, "y=Ax", "ink"), (c, W, "w", "ink"), (d, Z, "z", "accent"))
    for p, v, name, colour in parts:
        n = len(v)
        p.axes(0, 1.07 * n, -2.1, 2.1, xlabel="", ylabel="", xticks=[n // 2, n], yticks=[-1, 1], over=0.1, bare="x32")
        for i, t in enumerate(v):
            if abs(t) > 1e-9:
                p.segment((i + 0.5, 0), (i + 0.5, t), color=colour, width=0.7)
        p.label((n * 0.03, 1.95), name, pos="right", size="scriptsize")
