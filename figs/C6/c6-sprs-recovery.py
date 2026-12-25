"""C6, Chapter 9, fig:sprs-recovery. How often two methods find a sparse vector: 64 spikes and 64 cosines in R^64.

For each k from 1 to 30 there are 50 random vectors x with k entries that are not 0, at random places, with random
signs and sizes between 1 and 2. The method gets y = Ax. The program repeats the generator of examples/C6/sparse with
the seed 1, orthogonal matching pursuit with at most k steps, and basis pursuit by the simplex method. It checks that
both find all vectors for k <= 3, as the theorems promise, and the counts that the test of the package prints.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

M, N, TRIALS = 64, 128, 50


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

    def sparse(self, n, k):
        x = np.zeros(n)
        while k > 0:
            j = int(self.float() * n)
            if x[j] != 0:
                continue
            x[j] = 1 + self.float()
            if self.float() < 0.5:
                x[j] = -x[j]
            k -= 1
        return x


C = np.array([[M ** -0.5 if k == 0 else math.sqrt(2 / M) * math.cos(math.pi * k * (n + 0.5) / M) for k in range(M)]
              for n in range(M)])
A = np.hstack([np.eye(M), C])


def greedy(y, k):
    r, chosen, x = y.copy(), [], np.zeros(N)
    while len(chosen) < k and np.linalg.norm(r) > 1e-9:
        chosen.append(int(np.argmax(np.abs(A.T @ r))))
        c = np.linalg.lstsq(A[:, chosen], y, rcond=None)[0]
        r = y - A[:, chosen] @ c
    x[chosen] = c
    return x


def basis_pursuit(y, shift):
    """The simplex method of examples/C6/sparse: it starts at the basis of the spikes."""
    t = np.hstack([A, y[:, None], (y + shift)[:, None]])
    basis, sign = np.arange(M), np.where(t[:, -1] < 0, -1.0, 1.0)
    t *= sign[:, None]
    while True:
        price = t[:, :N].sum(axis=0)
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
    x = np.zeros(N)
    x[basis] = sign * t[:, N]
    return x


def shares():
    rng, start = Rand(1), Rand(1)
    shift = np.array([1e-7 * (1 + start.float()) for _ in range(M)])
    out = []
    for k in range(1, 31):
        g = b = 0
        for _ in range(TRIALS):
            x = rng.sparse(N, k)
            y = A @ x
            g += np.abs(greedy(y, k) - x).max() < 1e-6
            b += np.abs(basis_pursuit(y, shift) - x).max() < 1e-6
        out.append((int(g), int(b)))
    return out


ALT = ("Two falling curves against k from 0 to 30. The share of vectors that the greedy method finds is 1 up to k = 9 "
       "and falls to 0 near 25. The share of basis pursuit is 1 up to k = 20 and falls to 0.1 at 30. A line marks k = 3.")


@figure("c6-sprs-recovery", size=(FULL * 0.72, 2.1), aspect="auto", alt=ALT)
def recovery(a):
    s = shares()
    assert all(p == (TRIALS, TRIALS) for p in s[:3])
    assert s[19:25] == [(23, 50), (17, 47), (8, 45), (5, 43), (5, 32), (0, 26)]
    a.axes(0, 30, 0, 16, xlabel="k", ylabel="", xticks=[3, 10, 20, 30], yticks=[7.5, 15], yticklabels=["0.5", "1"], over=1.2)
    a.segment((3, 0), (3, 16), color="muted", width=0.6, dash="dashed")
    for i, colour, dash in ((0, "series1", "solid"), (1, "series2", "dashed")):
        a.polyline([(k + 1, 15 * s[k][i] / TRIALS) for k in range(30)], color=colour, dash=dash, width=1.2)
    a.text((17.6, 6), "greedy", pos="left", size="scriptsize", color="series1")
    a.text((26.2, 9), "basis pursuit", pos="right", size="scriptsize", color="series2")
