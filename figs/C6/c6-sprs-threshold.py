"""C6, Chapter 9, fig:sprs-threshold. A noisy record, its Haar coefficients with the level, and the cleaned record.

The record is f + z at 1024 points, f as in fig:sprs-coefficients and z normal with standard deviation 0.5, from the
generator of examples/C6/sparse with the seed 3. The program repeats alg:sprs-denoise and checks the estimate 0.4966 of
the deviation, the level 1.8488, the 21 coefficients above it, and the squared errors 253.70 before and 73.47 after.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


class Rand:
    """The splitmix64 generator of examples/C6/sparse."""

    def __init__(self, seed):
        self.s, self.mask = seed, 2 ** 64 - 1

    def float(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & self.mask
        z = self.s
        z = (z ^ z >> 30) * 0xBF58476D1CE4E5B9 & self.mask
        z = (z ^ z >> 27) * 0x94D049BB133111EB & self.mask
        return ((z ^ z >> 31) >> 11) / 2 ** 53

    def normal(self):
        u = 1 - self.float()
        return math.sqrt(-2 * math.log(u)) * math.cos(2 * math.pi * self.float())


N = 1024
T = (np.arange(N) + 0.5) / N
F = np.where(T < 0.4, 6 * T, np.where(T < 0.7, -2.0, 3.0))
RNG = Rand(3)
Y = F + 0.5 * np.array([RNG.normal() for _ in range(N)])


def haar(y):
    c, n = y.copy(), len(y)
    while n > 1:
        a, b = c[0:n:2].copy(), c[1:n:2].copy()
        c[:n // 2], c[n // 2:n] = (a + b) / 2 ** 0.5, (a - b) / 2 ** 0.5
        n //= 2
    return c


def inverse(c):
    y, n = c.copy(), 2
    while n <= len(c):
        s, d = y[:n // 2].copy(), y[n // 2:n].copy()
        y[0:n:2], y[1:n:2] = (s + d) / 2 ** 0.5, (s - d) / 2 ** 0.5
        n *= 2
    return y


C = haar(Y)
SIGMA = float(np.median(np.abs(C[N // 2:]))) / 0.6745
LEVEL = SIGMA * math.sqrt(2 * math.log(N))
D = np.sign(C) * np.maximum(np.abs(C) - LEVEL, 0)
D[0] = C[0]
G = inverse(D)
assert round(SIGMA, 4) == 0.4966 and round(LEVEL, 4) == 1.8488 and int(np.count_nonzero(D[1:])) == 21
assert round(float(np.sum((Y - F) ** 2)), 2) == 253.70 and round(float(np.sum((G - F) ** 2)), 2) == 73.47
assert abs(C[0]) > 8 and int(np.count_nonzero(np.abs(C[1:]) > 8)) == 7

ALT = ("Three panels. Left: a noisy record of a ramp, a low plateau and a high plateau. Middle: its Haar "
       "coefficients on a logarithmic axis of the index with two lines at 1.85 and -1.85. Nearly all coefficients "
       "with a large index lie between the lines. Right: the cleaned record, a staircase close to the ramp and the "
       "plateaus.")


@figure("c6-sprs-threshold", size=(FULL, 1.95), panels=3, share=False, aspect="auto", alt=ALT)
def threshold(left, mid, right):
    for a in (left, right):
        a.axes(0, 1, -3.8, 5, xlabel="t", ylabel="", xticks=[1], yticks=[-2, 3], over=0.06, origin=(0, -3.8))
    left.polyline(list(zip(T, Y)), color="accent", width=0.3)
    mid.axes(0, 10, -8, 8, xlabel="i", ylabel="", xticks=[0, 5, 10], xticklabels=["1", "2^5", "2^{10}"],
             yticks=[-5, 0, 5], over=0.6, origin=(0, -8))
    for s in (-LEVEL, LEVEL):
        mid.segment((0, s), (10, s), color="ink", width=0.6, dash="dashed")
    for i in range(1, N):
        v = float(C[i])
        if abs(v) <= 8:
            mid.point((math.log2(i), v), color="accent" if abs(v) > LEVEL else "muted", r=0.9 if abs(v) > LEVEL else 0.4)
    right.polyline([(t, f) for t, f in zip(T, F)], color="muted", width=0.6)
    right.polyline(list(zip(T, G)), color="accent", width=0.9)
