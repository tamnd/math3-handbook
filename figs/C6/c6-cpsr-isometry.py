"""C6, Chapter 10, fig:cpsr-isometry. The extreme eigenvalues of A_S^T A_S for 1000 random sets S of 8 columns.

For m = 32, 64 and 128 the generator of examples/C6/sparse with the seed 1 makes a matrix with 256 columns of normal
entries with the variance 1/m, and then the sets. The program checks the extreme values that the text prints: at m = 64
from 0.297 to 2.087, at m = 128 from 0.454 to 1.778, and at m = 160 from 0.491 to 1.704.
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


def extremes(m):
    rng = Rand(1)
    a = rng.matrix(m, 256)
    low, high = [], []
    for _ in range(1000):
        s = set()
        while len(s) < 8:
            s.add(int(rng.floats(1)[0] * 256))
        e = np.linalg.eigvalsh(a[:, sorted(s)].T @ a[:, sorted(s)])
        low.append(e[0])
        high.append(e[-1])
    return sorted(low), sorted(high)


SHOWN = {m: extremes(m) for m in (32, 64, 128)}
ALL = {**SHOWN, 160: extremes(160)}
VALUES = {m: (round(float(low[0]), 3), round(float(high[-1]), 3)) for m, (low, high) in ALL.items()}
assert VALUES == {32: (0.139, 2.868), 64: (0.297, 2.087), 128: (0.454, 1.778), 160: (0.491, 1.704)}, VALUES

ALT = ("Three panels for 32, 64 and 128 rows. In each one a rising curve above 1 shows the largest eigenvalues and a "
       "rising curve below 1 the smallest ones. The gap between the curves becomes narrower from panel to panel, but "
       "it stays wide.")


@figure("c6-cpsr-isometry", size=(FULL * 0.9, 1.8), panels=3, share=True, aspect="auto", alt=ALT)
def isometry(*panels):
    for p, (m, (low, high)) in zip(panels, SHOWN.items(), strict=True):
        p.axes(0, 1090, 0, 3.2, xlabel="", ylabel="", xticks=[500, 1000], yticks=[1, 2, 3], over=0.1)
        p.segment((0, 1), (1000, 1), color="muted", width=0.6, dash="dashed")
        for v, colour in ((high, "series1"), (low, "series2")):
            p.polyline([(i, v[min(i, 999)]) for i in range(0, 1001, 20)], color=colour, width=1.2)
        p.label((60, 2.8), f"m={m}", pos="right", size="scriptsize")
