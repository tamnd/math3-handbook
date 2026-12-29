"""P6, Chapter 11, fig:bsm-paths. Paths of the stock under P and under Q.

(a) Twenty paths of S_t = 100 exp((mu - sigma^2/2) t + sigma B_t) on [0, 1] with 252 steps, mu = 0.1 and sigma = 0.2,
from SplitMix64 with the seed 1107 (the generator of examples/P6/blackscholes), and the mean 100 e^{0.1 t} (dashed).
(b) The same normal increments with the rate 0.05 in place of mu, which gives the law of S under Q, and the mean
100 e^{0.05 t} (dashed). Each path of (b) is the path of (a) times e^{-0.05 t}; the program checks this.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _bsm import MU, R, SIGMA, normals, thin

N, STEPS = 20, 252
TIMES = np.linspace(0, 1, STEPS + 1)
Z = normals(1107, N * STEPS).reshape(N, STEPS)
B = np.concatenate([np.zeros((N, 1)), np.cumsum(math.sqrt(1 / STEPS) * Z, axis=1)], axis=1)
SP = 100 * np.exp((MU - SIGMA ** 2 / 2) * TIMES + SIGMA * B)
SQ = 100 * np.exp((R - SIGMA ** 2 / 2) * TIMES + SIGMA * B)

assert np.allclose(SQ, SP * np.exp(-(MU - R) * TIMES), rtol=1e-12)
assert 65 < SQ.min() and SP.max() < 155

ALT = ("Two panels with the same axes: the time from 0 to 1 and the price from 60 to 160. Each shows twenty random "
       "paths that start at 100 and spread out between about 70 and 150, with a dashed line that rises "
       "slowly from 100. In the second panel the paths have the same shapes but sit a little lower, more so near "
       "the time 1, and its dashed line ends at about 105 instead of about 110.")


@figure("p6-bsm-paths", size=(FULL, 2.1), panels=2, share=True, aspect="auto", alt=ALT)
def paths(a, b):
    for c, S, rate in ((a, SP, MU), (b, SQ, R)):
        c.axes(0, 1, 60, 165, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[80, 100, 120, 140, 160], over=0.05,
               origin=(0, 60), zero="")
        for j in range(N):
            c.path(thin(TIMES, S[j], 120), color="series1" if j % 2 == 0 else "muted", width=0.4)
        c.path([(0, 100), (1, round(100 * math.exp(rate), 3))], color="ink", width=0.8, dash="dashed")
