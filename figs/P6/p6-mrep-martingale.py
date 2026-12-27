"""P6, Chapter 8, fig:mrep-martingale. Paths of the martingale M_t = E[1{B_1 > 0} | F_t] = Phi(B_t / sqrt(1 - t)).

Six Brownian paths of 1000 steps on [0, 1] from SplitMix64 with the seed 81, the Source of examples/P6/representation:
the paths number 3 to 8 of the Source, each from the next 1000 normals. (a) The six paths of B. (b) The martingale M
along each of them; it starts at 1/2 and ends at 1{B_1 > 0}. The paths that end above 0 are in the first colour, the
two that end below 0 in the second.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _mrep import MART_SEED, Phi, path, thin

N = 1000
T = np.linspace(0, 1, N + 1)
PATHS = [path(MART_SEED, N, N * i) for i in range(2, 8)]
MART = [np.array([Phi(b[k] / math.sqrt(1 - T[k])) for k in range(N)] + [float(b[-1] > 0)]) for b in PATHS]

ENDS = [float(b[-1]) for b in PATHS]
assert sum(e > 0 for e in ENDS) == 4 and math.isclose(ENDS[4], -2.0963, abs_tol=5e-5)
assert all(math.isclose(m[0], 0.5) and 0 <= m.min() and m.max() <= 1 for m in MART)
assert all(math.isclose(m[990], float(e > 0), abs_tol=1e-3) for m, e in zip(MART, ENDS))
assert all(-2.6 < b.min() and b.max() < 2.6 for b in PATHS)

ALT = ("Two panels over the time interval from 0 to 1. The first one shows six ragged Brownian paths from 0; four end "
       "above 0, between about 0.45 and 1.5, and two end below 0, at about -0.9 and -2.1. The second one shows, for "
       "each path, the conditional probability that B at time 1 is positive. Every curve starts at one half, moves "
       "with its path, and is pushed to 1 or to 0 as the time nears 1: the four curves of the paths that end above 0 "
       "go to 1, one of them after a dip to about 0.5 near t = 0.9, and the two others fall to 0 by about t = 0.6.")


@figure("p6-mrep-martingale", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def martingale(a, b):
    a.axes(0, 1, -2.5, 2, xlabel="t", ylabel="B_t", xticks=[0.5, 1], yticks=[-2, -1, 1], over=0.06,
           origin=(0, -2.5), zero="")
    a.path([(0, 0), (1, 0)], color="muted", width=0.3)
    b.axes(0, 1, 0, 1, xlabel="t", ylabel="M_t", xticks=[0.5, 1], yticks=[0.5, 1], over=0.06, zero="")
    b.path([(0, 0.5), (1, 0.5)], color="muted", width=0.3, dash="dotted")
    for x, m, e in zip(PATHS, MART, ENDS):
        color = "series1" if e > 0 else "series2"
        a.curve(thin(T, x, 250), color=color, width=0.45)
        b.curve(thin(T, m, 250), color=color, width=0.45)
