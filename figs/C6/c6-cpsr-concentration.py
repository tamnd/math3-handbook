"""C6, Chapter 10, fig:cpsr-concentration. The squared length of Ax for 10^4 random matrices with 64 rows.

With x = e_1 only the first column counts, so each value is the mean of 64 squares of standard normal numbers, from the
generator of examples/C6/sparse with the seed 1. The program checks that the share of the values with a distance of at
least t from 1 stays below the bound of lem:cpsr-concentration, and the values 0.026 and 0.306 at t = 0.4.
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


M, TRIALS = 64, 10000
V = (Rand(1).normals(M * TRIALS).reshape(TRIALS, M) ** 2).mean(axis=1)
T = [i / 40 for i in range(4, 25)]


def share(t):
    return float((np.abs(V - 1) >= t).mean())


def bound(t):
    return 2 * math.exp(-M * (t * t / 4 - t ** 3 / 6))


assert all(share(t) <= bound(t) for t in T)
assert round(share(0.4), 3) == 0.026 and round(bound(0.4), 3) == 0.306, (share(0.4), bound(0.4))
WIDTH = 0.05
BARS = np.histogram(V, bins=np.arange(0.4, 1.9, WIDTH))[0] / TRIALS / WIDTH

ALT = ("Left: a histogram of the values, a hill with its top near 1 that reaches from 0.5 to 1.7. Right: two falling "
       "curves against t from 0.1 to 0.6 on a logarithmic scale. The dashed bound falls from 1.7 to 0.06 and the solid "
       "share from 0.6 to 0.002.")


@figure("c6-cpsr-concentration", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def concentration(a, b):
    a.axes(0.4, 1.9, 0, 2.5, xlabel="", ylabel="", xticks=[0.5, 1, 1.5], yticks=[1, 2], origin=(0.4, 0), over=0.05)
    for i, h in enumerate(BARS):
        x = 0.4 + i * WIDTH
        if h > 0:
            a.path([(x, 0), (x + WIDTH, 0), (x + WIDTH, h), (x, h)], closed=True, color="ink", width=0.4,
                   fill=tint("ink", 0.75))
    b.axes(0.05, 0.62, -3, 0.5, xlabel="t", ylabel="", xticks=[0.2, 0.4, 0.6], yticks=[-3, -2, -1, 0],
           yticklabels=["0.001", "0.01", "0.1", "1"], origin=(0.05, -3), over=0.02)
    b.polyline([(t, math.log10(bound(t))) for t in T], color="ink", dash="dashed", width=1.0)
    b.polyline([(t, math.log10(share(t))) for t in T], color="accent", width=1.2)
