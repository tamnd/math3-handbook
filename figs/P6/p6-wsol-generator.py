"""P6, Chapter 6, fig:wsol-generator. The martingale of the martingale problem for the Ornstein-Uhlenbeck process.

The equation dX = -X dt + dB from 1 and f(x) = x^2, with Lf(x) = 1 - 2 x^2. The scheme of Euler and Maruyama with
the step 1/256 on [0, 1], on 20000 paths from SplitMix64 with the seed 65 (examples/P6/weaksolutions, the first
sample of TestGenerator). (a) 30 paths of X. (b) The processes f(X_t) - int_0^t Lf(X_s) ds on the same 30 paths
(thin) and their mean over the 20000 paths (thick), which stays near f(1) = 1. The program checks the mean 1.0100 at
t = 1, that is 0.0100 for f(X_1) - f(1) - int Lf ds as in ex:wsol-generator-sample.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _wsol import euler, normals

P, K = 20000, 256
H = 1 / K
T = np.linspace(0, 1, K + 1)
W = math.sqrt(H) * normals(65, P * K).reshape(P, K)
X = euler(lambda x: -x, lambda x: 1.0 + 0 * x, 1.0, H, W)
M = X ** 2 - np.concatenate([np.zeros((P, 1)), np.cumsum((1 - 2 * X[:, :-1] ** 2) * H, axis=1)], axis=1)
MEAN = M.mean(axis=0)

assert round(float(MEAN[-1]), 4) == 1.0100 and abs(MEAN - 1).max() < 0.03
assert -1.0 < X[:30].min() and X[:30].max() < 2.3 and -0.8 < M[:30].min() and M[:30].max() < 6.8

ALT = ("Two panels. The first one shows 30 ragged paths that start at 1 and stay between about -0.9 and 2.2 "
       "on the interval from 0 to 1. The second one shows 30 ragged paths that start at 1 and spread between "
       "about -0.7 and 6.4, and one thick line that stays at the height 1 over the whole interval.")


@figure("p6-wsol-generator", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def generator(a, b):
    a.axes(0, 1, -1.5, 2.5, xlabel="t", ylabel="X_t", xticks=[0.5, 1], yticks=[-1, 1, 2], over=0.06,
           origin=(0, -1.5), zero="")
    a.path([(0, 0), (1, 0)], color="muted", width=0.3)
    for i in range(30):
        a.curve([(round(float(t), 4), round(float(y), 3)) for t, y in zip(T, X[i])], color="series1", width=0.25)
    b.axes(0, 1, -1, 7, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[1, 3, 5], over=0.06,
           origin=(0, -1), zero="")
    b.path([(0, 0), (1, 0)], color="muted", width=0.3)
    for i in range(30):
        b.curve([(round(float(t), 4), round(float(y), 3)) for t, y in zip(T, M[i])], color="series1", width=0.25)
    b.curve([(round(float(t), 4), round(float(y), 4)) for t, y in zip(T, MEAN)], color="series2", width=1.2)
