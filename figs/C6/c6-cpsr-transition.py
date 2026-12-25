"""C6, Chapter 10, fig:cpsr-transition. The share of recovered vectors for N = 128 and many pairs (m, k).

One generator of examples/C6/sparse with the seed 1 runs over m = 8, 16, ..., 120 and k = 4, 8, ... until no vector is
found. For each pair there are 20 random matrices and vectors. The program checks the row m = 64 that the text prints,
and that the curve m = k log(eN/k) runs through the cells with between 1 and 19 vectors or next to them.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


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


def count(rng, m, n, k, trials):
    found = 0
    for _ in range(trials):
        a = rng.matrix(m, n)
        x = rng.sparse(n, k)
        found += int(np.abs(basis_pursuit(a, a @ x) - x).max() < 1e-6)
    return found


N = 128
RNG = Rand(1)
CELLS = {}
for m in range(8, N, 8):
    for k in range(4, m + 1, 4):
        CELLS[m, k] = count(RNG, m, N, k, 20)
        if CELLS[m, k] == 0:
            break
assert [CELLS[64, k] for k in range(4, 37, 4)] == [20, 20, 20, 20, 18, 11, 7, 1, 0]


def rows(k):
    return k * math.log(math.e * N / k)


for m in range(16, N, 8):
    near = [k for k in range(4, m + 1, 4) if abs(rows(k) - m) <= 8]
    assert any(0 < CELLS.get((m, k), 0) < 20 for k in near), m

ALT = ("A grid of cells with m to the right and k upward. A dark region at the bottom right means that all vectors "
       "are found, and an empty region at the top left that none is. A band of gray cells, at most six cells high, "
       "lies between them. A curve rises through the band from the lower left to the upper right.")


@figure("c6-cpsr-transition", size=(FULL * 0.7, 2.3), aspect="auto", alt=ALT)
def transition(a):
    a.axes(0, 128, 0, 106, xlabel="m", ylabel="k", xticks=[32, 64, 96, 120], yticks=[20, 40, 60, 80, 100], over=2)
    for (m, k), c in CELLS.items():
        if c:
            a.path([(m - 4, k - 2), (m + 4, k - 2), (m + 4, k + 2), (m - 4, k + 2)], closed=True, color=None, layer=1,
                   fill=tint("ink", 1 - 0.8 * c / 20))
    a.polyline([(rows(k), k) for k in range(1, 100) if rows(k) <= 124], color="accent", width=1.2)
