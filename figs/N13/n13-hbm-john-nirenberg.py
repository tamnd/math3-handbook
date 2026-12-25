"""N13, Chapter 7, fig:hbm-john-nirenberg. Two generations of stopping cubes in the unit square.

f is a multiple of log|x - p| + log|x - q| on 64 x 64 cells, with p = (0.3, 0.62) and q = (0.71, 0.27). The factor makes the
largest mean oscillation over the squares of D(Q) equal to 1. The height is 1.4. The program checks for each generation that the
mean over a chosen square is above 1.4 and at most 5.6, and that the chosen squares fill at most the share 1/1.4 of the square
in which they are chosen.
"""

import numpy as np

from mhb.figlib import FULL, figure

M, S = 64, 1.4
X = (np.arange(M) + 0.5) / M
F = sum(np.log(np.hypot(X[:, None] - p, X[None, :] - q)) for p, q in ((0.3, 0.62), (0.71, 0.27)))


def largest(f):
    best, s = 0.0, M
    while s > 1:
        k = M // s
        b = f.reshape(k, s, k, s)
        best = max(best, np.abs(b - b.mean(axis=(1, 3), keepdims=True)).mean(axis=(1, 3)).max())
        s //= 2
    return best


F = F / largest(F)
assert abs(largest(F) - 1) < 1e-12


def stopping(i, j, s, m, first=True):
    d = np.abs(F[i:i + s, j:j + s] - m).mean()
    if d > S:
        assert not first and d <= 4 * S
        return [(i, j, s)]
    if s == 1:
        return []
    h = s // 2
    return [q for a in (0, h) for b in (0, h) for q in stopping(i + a, j + b, h, m, False)]


ONE = stopping(0, 0, M, F.mean())
TWO = []
for i, j, s in ONE:
    new = stopping(i, j, s, F[i:i + s, j:j + s].mean())
    assert sum(t * t for *_, t in new) <= s * s / S
    TWO += new
SHARES = [sum(t * t for *_, t in g) / M ** 2 for g in (ONE, TWO)]
assert SHARES[0] <= 1 / S and SHARES[1] <= SHARES[0] / S and TWO

ALT = ("Two unit squares. Left: gray stopping squares of several sizes, the largest ones beside two centers, one at "
       "the upper left and one at the lower right, and in the upper right corner, with smaller ones in the other two "
       "left corners. Right: the outlines of the same squares, and inside the large ones a few small dark squares "
       "near the two centers.")


def square(i, j, s):
    return [(i / M, j / M), ((i + s) / M, j / M), ((i + s) / M, (j + s) / M), (i / M, (j + s) / M)]


@figure("n13-hbm-john-nirenberg", size=(FULL * 0.95, 2.5), panels=2, share=True, alt=ALT)
def generations(left, right):
    for q in ONE:
        left.region(square(*q), color="ink", k=0.82)
        right.region(square(*q), color="ink", k=0.93)
    for q in TWO:
        right.region(square(*q), color="ink", k=0.45)
    for c in (left, right):
        for q in ONE:
            c.polygon(square(*q), color="accent", width=0.7)
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8)
    left.caption = "the first generation"
    right.caption = "the second generation"
