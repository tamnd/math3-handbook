"""N24, Chapter 3, fig:hske-rank. The kernel e^(xy) on the diagonal x = y and its best degenerate approximations.

A Gauss rule with 30 nodes gives s_n and e_n, and e_n(x) = (1/s_n) sum w_j e^(x y_j) e_n(y_j) gives the values between the
nodes. Left: the kernel and the ranks 1 and 2. Right: the errors k - k_N on the diagonal for N = 1, 2, 3, times 1, 20 and
600. The program checks the singular values and the errors .385972, .0201384 and .000584287 at the corner (1, 1).
"""

import numpy as np

from mhb.figlib import FULL, figure

_y, _w = np.polynomial.legendre.leggauss(30)
_y, _w = (_y + 1) / 2, _w / 2
_r = np.sqrt(_w)
_u, S, _ = np.linalg.svd(_r[:, None] * np.exp(np.outer(_y, _y)) * _r[None, :])
_e = _u[:, :3] / _r[:, None]
assert np.allclose(S[:4], [1.3530302, 0.10598322, 0.0035607491, 7.6379714e-5], rtol=1e-6)
X = np.linspace(0, 1, 81)
E = np.exp(np.outer(X, _y)) @ (_w[:, None] * _e) / S[:3]   # E[i, n] = e_(n+1)(x_i)
K = np.exp(X ** 2)
SUMS = [(S[:n] * E[:, :n] ** 2).sum(axis=1) for n in (1, 2, 3)]
FACTOR = (1, 20, 600)
ERR = [K - s for s in SUMS]
for _d, _v in zip(ERR, (0.385972, 0.0201384, 0.000584287)):
    assert abs(_d[-1] / _v - 1) < 1e-5 and abs(np.abs(_d).max() / _v - 1) < 1e-5

ALT = ("Two pictures over the interval from 0 to 1. Left: the kernel rises from 1 to 2.72. The approximation of rank 1 "
       "starts at 0.72, touches the kernel almost at one point and ends at 2.33. The dashed curve of rank 2 lies on the kernel at this "
       "scale. Right: the error for rank 1, the error for rank 2 times 20 and the error for rank 3 times 600. All three "
       "are positive and at most 0.41, and largest at x = 1. They have one, two and three low points close to 0.")
LOW = [int(((d[1:-1] < d[:-2]) & (d[1:-1] < d[2:])).sum()) for d in ERR]
assert LOW == [1, 2, 3], LOW
assert all(d.min() > 0 and (f * d).max() < 0.41 for f, d in zip(FACTOR, ERR))


@figure("n24-hske-rank", size=(FULL, 2.3), panels=2, aspect="auto", alt=ALT)
def rank(a, b):
    a.axes(0, 1.0, 0, 2.8, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1, 2], over=0.07)
    a.curve(list(zip(X, K)), color="light", width=3.2)
    a.curve(list(zip(X, SUMS[0])), color="series1", width=1.2)
    a.curve(list(zip(X, SUMS[1])), color="series2", width=1.2, dash="dashed")
    a.label((0.62, SUMS[1][50]), "k, k_2", pos="above left", size="footnotesize", color="series2", gap=4)
    a.label((0.9, SUMS[0][72]), "k_1", pos="below right", size="footnotesize", color="series1", gap=2)
    b.axes(0, 1.0, 0, 0.45, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.2, 0.4], over=0.05)
    for n, d in enumerate(ERR):
        b.curve(list(zip(X, FACTOR[n] * d)), color=f"series{n + 1}", width=1.2)
    b.label((0.06, 0.40), "k - k_1", pos="right", size="footnotesize", color="series1")
    b.label((0.36, 0.40), r"20 (k - k_2)", pos="right", size="footnotesize", color="series2")
    b.label((0.36, 0.30), r"600 (k - k_3)", pos="right", size="footnotesize", color="series3")
