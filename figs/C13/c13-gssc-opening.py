"""C13, Chapter 6, fig:gssc-opening. The AR(1) chain X_{n+1} = 0.9 X_n + sqrt(0.19) xi_{n+1} from X_0 = 3, with the
normal variables of numpy's generator with the seed 61. Left: the first 300 steps and the band [-1, 1]. Right: the
running mean of X_k^2 for n from 10 to 10^6 at 200 points evenly spaced in log10 n, and the limit 1. Checked: the
path starts at 3; the running mean at n = 10^6 lies within 0.03 of 1, about seven standard errors, since the
asymptotic variance of X^2 under the chain is 2(1 + rho^2)/(1 - rho^2) = 19.05; the fraction of the 10^6 times in
[-1, 1] lies within 0.02 of 2 Phi(1) - 1 = 0.682689."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

RHO = 0.9
S = math.sqrt(1 - RHO * RHO)
N = 10 ** 6
XI = np.random.default_rng(61).standard_normal(N)
X = np.empty(N)
X[0] = 3.0
for k in range(1, N):
    X[k] = RHO * X[k - 1] + S * XI[k]
RUN = np.cumsum(X * X) / np.arange(1, N + 1)
NS = np.unique(np.round(np.logspace(1, 6, 200)).astype(int))
PIC = math.erf(1 / math.sqrt(2))
assert X[0] == 3.0 and len(NS) > 150
assert abs(RUN[-1] - 1) < 0.03
assert abs(np.mean(np.abs(X) <= 1) - PIC) < 0.02
assert abs(2 * (1 + RHO ** 2) / (1 - RHO ** 2) - 19.05) < 0.01
T = 300
HI = math.ceil(max(RUN[n - 1] for n in NS) * 2) / 2
assert min(RUN[n - 1] for n in NS) > 0.5
YMAX = max(3.2, float(np.abs(X[:T]).max()) + 0.2)

ALT = (f"Two panels. Left: a jagged path over 300 steps that starts at 3, falls to the band from minus 1 to 1 "
       f"within about ten steps, and then wanders between about minus {abs(X[:T].min()):.1f} and "
       f"{X[30:T].max():.1f}, inside the band most of the time. Right: the running mean of the square against "
       f"the time on a log scale from 10 to a million. It starts near {RUN[9]:.1f}, falls, and settles on the "
       f"dashed line at 1.")


@figure("c13-gssc-opening", size=(FULL, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def draw(a, b):
    a.axes(0, 3, -YMAX, YMAX, xlabel="n", ylabel="X_n", xticks=[0, 1, 2, 3], xticklabels=["0", "100", "200", "300"],
           yticks=[-3, -1, 0, 1, 3], origin=(0, -YMAX), over=0.25)
    a.region([(0, -1), (3, -1), (3, 1), (0, 1)], color="muted")
    a.curve(np.c_[np.arange(T) / 100, X[:T]], color="series1", width=style.VECTOR)
    hi = HI
    b.axes(1, 6, 0.5, hi, xlabel=r"\log_{10} n", ylabel=r"\text{mean of } X_k^2", xticks=range(1, 7),
           yticks=list(np.arange(0.5, HI + 0.01, 0.5)), origin=(1, 0.5), over=0.25)
    b.segment((1, 1), (6, 1), color="muted", width=style.CTRL, dash="dashed")
    pts = [(math.log10(n), RUN[n - 1]) for n in NS]
    b.curve(pts, color="series1")
