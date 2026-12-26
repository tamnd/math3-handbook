"""P6, Chapter 1, fig:qvs-fv-path. A Brownian path B on [0, 1], the process A_t = int_0^t B_s ds and its variation
V_t = int_0^t |B_s| ds.

The path has 2000 steps and the generator has seed 4; the integrals are trapezoid sums on the grid. The program
checks that |A| <= V, that V is increasing, that A rises where B > 0 and falls where B < 0, and that B changes sign.
"""

import numpy as np
from _qvs import thin, walk

from mhb.figlib import FULL, figure

N = 2000
H = 1 / N
B = walk(np.random.default_rng(4), N, H)
T = H * np.arange(N + 1)
A = np.concatenate([[0.0], np.cumsum(H * (B[1:] + B[:-1]) / 2)])
V = np.concatenate([[0.0], np.cumsum(H * np.abs(B[1:] + B[:-1]) / 2)])
assert np.all(np.abs(A) <= V + 1e-12) and np.all(np.diff(V) >= 0)
D = np.diff(A)
MID = (B[1:] + B[:-1]) / 2
assert np.all(D[MID > 0] > 0) and np.all(D[MID < 0] < 0)
assert B.min() < -0.2 and B.max() > 0.2
YB = (float(B.min()) - 0.1, float(B.max()) + 0.1)
YA = (min(0.0, float(A.min())) - 0.05, float(V[-1]) + 0.08)

ALT = ("Two panels with the time from 0 to 1. Left: a ragged Brownian path that crosses 0. Right: a smooth solid "
       "curve A that rises while the path on the left is above 0 and falls while it is below 0, and a dashed curve V "
       "that starts with A at 0 and rises all the time, staying above the solid curve.")


@figure("p6-qvs-fv-path", size=(FULL, 2.1), panels=2, aspect="auto", share=False, alt=ALT)
def fv_path(a, b):
    a.axes(0, 1.05, *YB, xlabel="t", ylabel="B_t", xticks=[0.5, 1], yticks=(), over=0.05, zero="", halo=True)
    a.curve(thin(T, B, cols=300), color="series1", width=0.6)
    b.axes(0, 1.05, *YA, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=(), over=0.05, zero="", halo=True)
    b.curve([(float(t), float(y)) for t, y in zip(T[::10], A[::10])], color="series1", width=1.0)
    b.curve([(float(t), float(y)) for t, y in zip(T[::10], V[::10])], color="series2", width=1.0, dash="dashed")
    b.label((1.0, float(A[-1])), "A_t", pos="right")
    b.label((1.0, float(V[-1])), "V_t", pos="right")
