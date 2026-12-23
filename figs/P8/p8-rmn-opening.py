"""P8, Chapter 6, fig:rmn-opening. Lengths and singular values for a 1000 x 250 matrix of random signs.

The program draws 100 matrices of independent random signs with a fixed seed. For the first one it computes the lengths
|Ax| for 250 independent random unit vectors x, and the singular values as the roots of the eigenvalues of A^T A. It
checks the numbers of the text: the range of the lengths, the ends of the singular values of the first matrix, and the
ranges of the two ends in the 100 samples.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

M, N = 1000, 250
rng = np.random.default_rng(6)
low, high = [], []
for k in range(100):
    a = rng.integers(0, 2, (M, N)) * 2.0 - 1
    s = np.sqrt(np.linalg.eigvalsh(a.T @ a))
    low.append(s[0])
    high.append(s[-1])
    if k == 0:
        SING = s
        x = rng.standard_normal((N, N))
        LEN = np.linalg.norm(a @ (x / np.linalg.norm(x, axis=0)), axis=0)
assert np.allclose([LEN.min(), LEN.max()], [29.8, 34.1], atol=0.05)
assert np.allclose([SING[0], SING[-1]], [16.1, 47.0], atol=0.05)
assert np.allclose([min(high), max(high)], [46.4, 48.0], atol=0.05)
assert np.allclose([min(low), max(low)], [15.5, 16.4], atol=0.05)
MID, LO, HI = math.sqrt(M), math.sqrt(M) - math.sqrt(N), math.sqrt(M) + math.sqrt(N)
assert np.allclose([MID, LO, HI], [31.6, 15.8, 47.4], atol=0.05)
assert math.isclose(np.sum(SING**2), M * N, rel_tol=1e-9)

ALT = ("Two histograms over the same axis from 10 to 52. (a) The 250 lengths are in a few narrow bars near 31.6. "
       "(b) The 250 singular values fill the interval from 16 to 47 with a flat arch. Dashed lines mark 15.8 and "
       "47.4, a solid line marks 31.6.")


@figure("p8-rmn-opening", size=(FULL, 1.6), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    for c, data, top, words in ((a, LEN, 200, "lengths for $250$ directions"), (b, SING, 20, "singular values")):
        c.axes(10, 52, 0, top, xlabel="", ylabel="", xticks=[20, 30, 40, 50], yticks=[top // 2], origin=(10, 0),
               over=0.02)
        count, edge = np.histogram(data, bins=np.arange(10, 53, 1.0))
        assert count.sum() == N and count.max() < top
        for k, h in enumerate(count):
            if h:
                c.region([(edge[k], 0), (edge[k + 1], 0), (edge[k + 1], h), (edge[k], h)], color="accent")
        c.segment((MID, 0), (MID, top), color="ink", width=0.7)
        for v in (LO, HI):
            c.segment((v, 0), (v, top), color="ink", width=0.7, dash="dashed")
        c.caption = words
