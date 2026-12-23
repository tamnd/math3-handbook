"""G12, Chapter 9, fig:wint-density.

The density (1 - cos(x - y))/(4 pi^2) of the angles of a random matrix of U(2), as a tint on the square, with the angles
of 400 random matrices.

The program checks that the density has the integral 1, and that the share of the matrices with an angle of less than pi/2
between the eigenvalues is near (pi/2 - 1)/pi in 40000 samples.
"""

import math

import numpy as np

from _wint import random_unitary
from mhb.figlib import figure, tint

A = 2 * math.pi
rng = np.random.default_rng(20)


def density(x, y):
    return (1 - np.cos(x - y)) / (4 * math.pi ** 2)


g = (np.arange(200) + 0.5) * A / 200
assert abs(density(g[:, None], g[None, :]).mean() * A * A - 1) < 1e-9


def pairs(count):
    out = np.empty((count, 2))
    for i in range(count):
        out[i] = rng.permutation(np.angle(np.linalg.eigvals(random_unitary(rng, 2))) % A)
    return out


big = pairs(40000)
d = abs(big[:, 0] - big[:, 1])
assert abs((np.minimum(d, A - d) < math.pi / 2).mean() - (math.pi / 2 - 1) / math.pi) < 0.01
PTS = big[:400]
N = 32                                  # strips for x - y in [0, 2 pi]


def strip(a, b):
    """The part of the square with a <= x - y <= b, for 0 <= a < b <= 2 pi."""
    return [(a, 0), (b, 0), (A, A - b), (A, A - a)]


ALT = ("A square with a dark band above and below the diagonal and a white diagonal. The dots of 400 matrices lie in the "
       "dark bands and avoid the diagonal.")


@figure("g12-wint-density", size=(3.7, 3.4), alt=ALT)
def picture(c):
    for i in range(N):
        a, b = A * i / N, A * (i + 1) / N
        k = density((a + b) / 2, 0) * 2 * math.pi ** 2      # between 0 and 1
        fill = tint("accent", 1 - 0.55 * k)
        wide = min(b + 0.02, A)                              # no gap between two strips
        c.path(strip(a, wide), closed=True, color=None, fill=fill, layer=0)
        c.path([(y, x) for x, y in strip(a, wide)], closed=True, color=None, fill=fill, layer=0)
    c.path([(0, 0), (A, 0), (A, A), (0, A)], closed=True, color="ink", width=0.8)
    c.path([(0, 0), (A, A)], color="muted", width=0.5)
    for p in PTS:
        c.point(p, color="ink", r=0.75)
    for v, name in ((0, "0"), (math.pi, r"\pi"), (A, r"2\pi")):
        c.label((v, 0), name, pos="below", gap=4)
        c.label((0, v), name, pos="left", gap=4)
    c.label((A * 0.75, 0), r"\theta_1", pos="below", gap=4)
    c.label((0, A * 0.75), r"\theta_2", pos="left", gap=4)
