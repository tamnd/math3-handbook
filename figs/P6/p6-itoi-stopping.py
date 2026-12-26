"""P6, Chapter 2, fig:itoi-stopping. An integral, its stopped path, and the integral of the stopped integrand.

One path of 2000 steps on [0, 1] from numpy's default generator with the seed 16, and tau the first grid time with
|B| >= 1. The integrals are left sums on the grid. The stopped sum and the sum of B 1{t_k < tau} agree term by term,
and the program checks this, and that the stopped value is near (B_tau^2 - tau)/2.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _itoi import thin, walk

N = 2000
B = walk(np.random.default_rng(16), N, 1 / N)
T = np.linspace(0, 1, N + 1)
K = int(np.argmax(np.abs(B) >= 1))
TAU = float(T[K])
D = np.diff(B)
I = np.concatenate([[0.0], np.cumsum(B[:-1] * D)])
STOP = I[np.minimum(np.arange(N + 1), K)]
J = np.concatenate([[0.0], np.cumsum(B[:-1] * (T[:-1] < TAU) * D)])

assert abs(B[K]) >= 1 and np.all(np.abs(B[:K]) < 1) and 0.2 < TAU < 0.8
assert np.max(np.abs(STOP - J)) < 1e-12
assert abs(STOP[-1] - (B[K] ** 2 - TAU) / 2) < 0.05
assert -1.6 < B.min() and B.max() < 1.6 and -0.6 < I.min() and I.max() < 0.6

ALT = ("Two panels. The first one shows a Brownian path and two dashed horizontal levels at 1 and -1; the path first "
       "reaches the level -1 at a time tau, marked by a vertical dotted line, and goes on after it, dipping below -1 "
       "near the time 0.8. The second one shows the integral as a gray curve on the "
       "whole interval, and the stopped integral, which follows the gray curve up to tau and is flat after it; a "
       "dashed curve lies on top of the stopped integral.")


@figure("p6-itoi-stopping", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def stopping(a, b):
    a.axes(0, 1, -1.6, 1.6, xlabel="t", ylabel="B_t", xticks=[0.5, 1], yticks=[-1, 0, 1], over=0.08, origin=(0, -1.6),
           zero="")
    for y in (1, -1):
        a.path([(0, y), (1, y)], color="muted", width=0.5, dash="dashed")
    a.path([(TAU, -1.6), (TAU, 1.6)], color="ink", width=0.5, dash="dotted")
    a.label((TAU, -1.6), r"\tau", pos="below", size="footnotesize")
    a.curve(thin(T, B, 320), color="series1", width=0.5)
    lo, hi = -0.6, 0.6
    b.axes(0, 1, lo, hi, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-0.5, 0, 0.5], over=0.08, origin=(0, lo),
           zero="")
    b.path([(0, 0), (1, 0)], color="muted", width=0.3)
    b.path([(TAU, lo), (TAU, hi)], color="ink", width=0.5, dash="dotted")
    b.label((TAU, lo), r"\tau", pos="below", size="footnotesize")
    b.curve(thin(T, I, 320), color="muted", width=0.7)
    b.curve(thin(T, STOP, 320), color="series2", width=1.2)
    b.curve(thin(T, J, 320), color="ink", width=0.6, dash="dashed")
