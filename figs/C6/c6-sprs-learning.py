"""C6, Chapter 9, fig:sprs-learning. Columns learned from pictures of bars, and the falling error.

The data are 200 pictures of 4 by 4 points. Each is the sum of 2 of the 8 bars (4 rows, 4 columns, unit vectors) with
random signs and weights between 1 and 2, from the generator of examples/C6/sparse with the seed 3. The program
repeats alg:sprs-dictionary-learning with 8 columns and codes with 2 entries, from two starts: the data 1 to 8 and the
data 17 to 24. It checks that no error grows, that the first start ends at the 8 bars with relative error 0, and that
the second one finds 6 bars and stops at the relative error 0.271.
"""

import math

import numpy as np

from mhb.figlib import FILL, FULL, figure, tint

P, K, COUNT = 4, 2, 200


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


BARS = np.zeros((P * P, 2 * P))
for b in range(P):
    BARS[[b * P + i for i in range(P)], b] = P ** -0.5
    BARS[[i * P + b for i in range(P)], P + b] = P ** -0.5
RNG = Rand(3)
Y = BARS @ np.array([RNG.sparse(2 * P, K) for _ in range(COUNT)]).T


def greedy(a, y):
    r, chosen, x = y.copy(), [], np.zeros(a.shape[1])
    while len(chosen) < K and np.linalg.norm(r) > 1e-9:
        chosen.append(int(np.argmax(np.abs(a.T @ r))))
        c = np.linalg.lstsq(a[:, chosen], y, rcond=None)[0]
        r = y - a[:, chosen] @ c
    x[chosen] = c
    return x


def learn(first, rounds):
    d = Y[:, first:first + 2 * P] / np.linalg.norm(Y[:, first:first + 2 * P], axis=0)
    x, errors = np.zeros((2 * P, COUNT)), []
    for _ in range(rounds):
        for i in range(COUNT):
            z = greedy(d, Y[:, i])
            if np.linalg.norm(Y[:, i] - d @ z) < np.linalg.norm(Y[:, i] - d @ x[:, i]):
                x[:, i] = z
        d = np.linalg.lstsq(x.T, Y.T, rcond=None)[0].T
        size = np.linalg.norm(d, axis=0)
        d, x = d / size, x * size[:, None]
        errors.append(float(np.linalg.norm(Y - d @ x) / np.linalg.norm(Y)))
    assert all(b <= a + 1e-12 for a, b in zip(errors, errors[1:]))
    return d, errors


ALT = ("Two panels. Left: two rows of eight small pictures of 4 by 4 cells. The first row, from the first start, shows "
       "the four rows and the four columns, one bar each. In the second row two pictures are mixtures of bars. Right: "
       "the relative error against the rounds 1 to 12. The first curve falls from 0.51 to 0 in eight rounds, the second "
       "falls from 0.53 and stays at 0.27.")


@figure("c6-sprs-learning", size=(FULL * 0.95, 1.7), panels=2, share=False, aspect="auto", ratios=(1.45, 1), alt=ALT)
def learning(left, right):
    (good, falls), (bad, stops) = learn(0, 12), learn(16, 40)
    for d, count in ((good, 8), (bad, 6)):
        assert int((np.abs(BARS.T @ d) > 0.99).sum()) == count
    assert falls[8] < 1e-3 and round(falls[0], 3) == 0.512 and round(stops[-1], 3) == 0.271
    h = 0.62                                # the height of a cell, so that the cells look square
    left.view(-0.2, 8 * 5, -0.6, 11)
    for d, base in ((good, 6), (bad, 1.5)):
        near = np.argmax(np.abs(BARS.T @ d), axis=0)
        for place, j in enumerate(np.argsort(near, kind="stable")):
            col = d[:, j] * np.sign(d[np.argmax(np.abs(d[:, j])), j])
            for i in range(P * P):
                x, y, v = place * 5 + i % P, base + h * (P - 1 - i // P), float(col[i])
                left.path([(x, y), (x + 1, y), (x + 1, y + h), (x, y + h)], color=None, closed=True, layer=FILL,
                          fill=tint("accent" if v > 0 else "muted", 1 - min(1, abs(v) / 0.5) * 0.9))
            left.polygon([(place * 5, base), (place * 5 + P, base), (place * 5 + P, base + P * h),
                          (place * 5, base + P * h)], width=0.4)
    right.axes(0, 12, 0, 6, xlabel=r"\text{round}", ylabel="", xticks=[4, 8, 12], yticks=[2.5, 5], yticklabels=["0.25", "0.5"], over=0.6)
    right.polyline([(i + 1, 10 * e) for i, e in enumerate(falls)], color="accent", width=1.2)
    right.polyline([(i + 1, 10 * e) for i, e in enumerate(stops[:12])], color="ink", width=1.0, dash="dashed")
