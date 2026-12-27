"""P6, Chapter 6, fig:wsol-modulus. The modulus of continuity of the approximations.

The equation of ex:wsol-scheme-law, dX = sigma(X) dB from 0 with sigma(x) = 1 + min(1, sqrt|x|). The scheme with the
steps h = 1/4, 1/16 and 1/256, all driven by one Brownian path on the grid of step 1/256 of [0, 1], and between the
points k h the continuous interpolation X^h_t = X^h_{kh} + sigma(X^h_{kh}) (B_t - B_{kh}). Numpy's default generator
with the seed 65. (a) The three approximations on one path: h = 1/4 dotted, 1/16 dashed, 1/256 solid. (b) The mean
over 500 paths of the modulus w(delta) = max |X^h_t - X^h_s| over |t - s| <= delta on the grid, for delta = k/64 with
k = 1, ..., 16, for the three steps; the three curves nearly agree, which is the bound of the proof of
thm:wsol-existence.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _wsol import sqrt_sigma

N, P = 256, 500
rng = np.random.default_rng(65)
DB = np.sqrt(1 / N) * rng.standard_normal((P, N))
B = np.concatenate([np.zeros((P, 1)), np.cumsum(DB, axis=1)], axis=1)
T = np.linspace(0, 1, N + 1)


def scheme(m):
    """The interpolated scheme with the step m/N on the grid, for all paths."""
    x = np.empty((P, N + 1))
    x[:, 0] = 0.0
    for k in range(0, N, m):
        base, s = x[:, k], sqrt_sigma(x[:, k])
        x[:, k + 1:k + m + 1] = base[:, None] + s[:, None] * (B[:, k + 1:k + m + 1] - B[:, k:k + 1])
    return x


X = {m: scheme(m) for m in (64, 16, 1)}
DELTAS = np.arange(1, 17) / 64


def modulus(x, lag):
    """The mean over the paths of the largest oscillation of x over lag + 1 consecutive grid points."""
    v = np.lib.stride_tricks.sliding_window_view(x, lag + 1, axis=1)
    return float((v.max(axis=2) - v.min(axis=2)).max(axis=1).mean())


W = {m: [modulus(X[m], int(round(d * N))) for d in DELTAS] for m in X}

assert all(abs(W[64][i] - W[1][i]) < 0.15 * W[1][i] for i in range(16))
assert all(np.diff(W[m]).min() > 0 for m in W) and max(max(w) for w in W.values()) < 2
assert np.abs(X[1][0]).max() < 3.95 and np.abs(X[64][0]).max() < 3.95
assert [round(W[m][i], 3) for m in (64, 1) for i in (0, -1)] == [0.619, 1.761, 0.647, 1.888]

ALT = ("Two panels. The first one shows three ragged paths on the time interval from 0 to 1, one dotted, one dashed "
       "and one solid, that start at 0 and stay close to each other. The second one shows three increasing curves of "
       "the mean modulus against delta from 0 to 0.25, close together, the dotted one a little lower for the larger "
       "delta, that rise steeply at first and then more slowly.")


@figure("p6-wsol-modulus", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def modulus_fig(a, b):
    a.axes(0, 1, -4, 4, xlabel="t", ylabel="X^h_t", xticks=[0.5, 1], yticks=[-3, 3], over=0.06,
           origin=(0, -4), zero="")
    a.path([(0, 0), (1, 0)], color="muted", width=0.3)
    for m, dash in ((64, "dotted"), (16, "dashed"), (1, "solid")):
        a.curve([(round(float(t), 4), round(float(y), 3)) for t, y in zip(T, X[m][0])],
                color="series1" if m == 1 else "series2", width=0.5, dash=dash)
    top = max(max(w) for w in W.values())
    b.axes(0, 0.25, 0, 2, xlabel="\\delta", ylabel="", xticks=[0.125, 0.25], yticks=[0.5, 1, 1.5], over=0.01)
    for m, dash in ((64, "dotted"), (16, "dashed"), (1, "solid")):
        b.curve([(round(float(d), 4), round(w, 4)) for d, w in zip(DELTAS, W[m])],
                color="series1" if m == 1 else "series2", width=0.6, dash=dash)
    assert top < 2
