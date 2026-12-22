"""N13, Chapter 9, fig:hwt-algorithm. The algorithm of Rubio de Francia for the maximal function of a table.

h is a table of 128 cells with two bumps and a spike. M h is the largest mean over the blocks of neighboring cells that contain the
cell, and B = 4. The program checks h <= Rh, |Rh| <= 2 |h| in l^2 and M(Rh) <= 8 Rh.
"""

import numpy as np

from mhb.figlib import FULL, figure

N, B = 128, 4.0
X = (np.arange(N) + 0.5) / N
H = np.maximum(0, 1 - ((X - 0.28) / 0.09) ** 2) + 0.6 * (np.abs(X - 0.68) < 0.05) + 1.3 * (np.abs(X - 0.85) < 0.008)


def maximal(h):
    out = np.zeros(N)
    for i in range(N):
        m = np.cumsum(h[i:]) / np.arange(1, N - i + 1)
        out[i:] = np.maximum(out[i:], np.maximum.accumulate(m[::-1])[::-1])
    return out


SUMS, term = [H], H
for k in range(1, 26):
    term = maximal(term) / (2 * B)
    SUMS.append(SUMS[-1] + term)
R = SUMS[-1]
MR = maximal(R)
assert np.all(R >= H) and np.linalg.norm(R) <= 2 * np.linalg.norm(H)
assert np.all(MR <= 2 * B * R * (1 + 1e-9)) and np.max(MR / R) > 5

ALT = ("Two panels over the interval from 0 to 1. Left: a gray function with a round bump, a block and a thin spike, and above it "
       "curves that lift the function a little everywhere and leave its shape. Right: the last of these curves, and below it a "
       "flat curve, one eighth of its maximal function, which touches it where the function was 0.")


def steps(y):
    return [p for i, v in enumerate(y) for p in ((i / N, float(v)), ((i + 1) / N, float(v)))]


@figure("n13-hwt-algorithm", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="auto", ratios=(1, 1), alt=ALT)
def algorithm(left, right):
    left.region([(0, 0)] + steps(H) + [(1, 0)], color="ink", k=0.82)
    for c in (left, right):
        c.axes(0, 1, 0, 1.6, xlabel="x", ylabel="", xticks=[1], yticks=[0.5, 1, 1.5], origin=(0, 0), zero="0", over=0.1)
    for s in SUMS[1:5]:
        left.path(steps(s), color="accent", width=0.7)
    left.path(steps(H), color="ink", width=0.8)
    right.path(steps(R), color="accent", width=1.1)
    right.path(steps(MR / (2 * B)), color="ink", width=1.0, dash="dashed")
    left.caption = r"$h$ and the partial sums"
    right.caption = r"$\mathcal{R} h$ and $\frac18 M(\mathcal{R} h)$"
