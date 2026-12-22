"""P4, Chapter 9, fig:gpr-fbm. A path of fractional Brownian motion for H = 0.3, 0.5 and 0.8, numpy seed 11.

The covariance at the times k/512, k = 1, ..., 512, is factored by Cholesky, and each panel uses the same 512 normal
numbers. The program checks that for H = 0.5 the factor gives the cumulated sums of the normal numbers.
"""

import numpy as np

from _gpr import factor, pts
from mhb.figlib import FULL, figure

N, HS = 512, (0.3, 0.5, 0.8)
T = np.arange(1, N + 1) / N
Z = np.random.default_rng(11).standard_normal(N)
PATHS, TURNS = [], []
for h in HS:
    p = T ** (2 * h)
    K = (p[:, None] + p[None, :] - np.abs(T[:, None] - T[None, :]) ** (2 * h)) / 2
    x = np.concatenate([[0.0], factor(K) @ Z])
    PATHS.append(x)
    d = np.diff(x)
    TURNS.append(int((d[1:] * d[:-1] < 0).sum()))
assert np.abs(PATHS[1][1:] - np.cumsum(Z) / np.sqrt(N)).max() < 1e-10
assert TURNS[0] > TURNS[1] > TURNS[2]
LOW, TOP = min(x.min() for x in PATHS), max(x.max() for x in PATHS)

if __name__ == "__main__":
    print("turns", TURNS, "range", LOW, TOP)

ALT = ("Three paths on [0, 1] that start at 0 and have the same large shape. (a) For H = 0.3 the path is a thick band of "
       "fast jumps up and down. (b) For H = 0.5 it is a path of Brownian motion. (c) For H = 0.8 it is much smoother.")


@figure("p4-gpr-fbm", size=(FULL, 2.0), panels=3, aspect="auto", alt=ALT)
def fbm(*panels):
    lo, hi = float(np.floor(LOW)), float(np.ceil(TOP))
    for i, (p, h, x) in enumerate(zip(panels, HS, PATHS)):
        p.axes(0, 1.05, lo, hi, xlabel="t", ylabel="X_t", xticks=[0.5, 1],
               yticks=[v for v in range(int(lo), int(hi) + 1) if v], over=0.06, halo=True)
        p.curve(pts(np.concatenate([[0.0], T]), x), color="accent", width=0.6)
        p.caption = f"$H = {h}$"
