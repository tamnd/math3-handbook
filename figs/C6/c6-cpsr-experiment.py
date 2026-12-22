"""C6, Chapter 10, fig:cpsr-experiment. How often basis pursuit finds a vector with 8 entries from m random numbers.

For each m the generator of examples/C6/sparse with the seed 1 makes 200 pairs of an m by 256 matrix of normal entries
and a vector. The program checks the counts of the Go test, that they grow with m, and that all are found at m = 64.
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


def count(rng, m, n, k, trials):
    found = 0
    for _ in range(trials):
        a = rng.matrix(m, n)
        x = rng.sparse(n, k)
        found += int(np.abs(basis_pursuit(a, a @ x) - x).max() < 1e-6)
    return found


ALT = ("A rising curve through seven points against m from 16 to 64. It is 0 at 16, 0.01 at 24, 0.2 at 32, 0.7 at 40, "
       "0.98 at 48 and 1 from 56 on.")


@figure("c6-cpsr-experiment", size=(FULL * 0.7, 1.9), aspect="auto", alt=ALT)
def experiment(a):
    ms = list(range(16, 65, 8))
    found = [count(Rand(1), m, 256, 8, 200) for m in ms]
    assert found == [0, 2, 43, 140, 195, 200, 200], found
    assert found == sorted(found)
    a.axes(0, 71, 0, 1.1, xlabel="m", ylabel="", xticks=ms, yticks=[0.5, 1], over=0.1)
    a.polyline([(m, c / 200) for m, c in zip(ms, found, strict=True)], color="accent", width=1.2)
    for m, c in zip(ms, found, strict=True):
        a.point((m, c / 200), color="accent")
