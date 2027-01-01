"""C13, Chapter 8, fig:drmc-clt. Histogram of sqrt(n) times the chain average of f(x) = x for the AR(1) chain
X_{k+1} = 0.9 X_k + sqrt(0.19) Z_{k+1} over 10^4 chains of length n = 1000 started from pi = N(0, 1), with numpy's
generator and the seed 88, in bins of width 1 on [-15, 15]. Solid: the density of N(0, 19) of thm:drmc-chain-clt.
Dashed: the density of N(0, 1). Checked: the sample variance lies within 1 of the exact variance 18.82 for n = 1000
(Section 8.8); fewer than 1 percent of the values lie outside [-15, 15]."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import WIDE, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

RHO, NCH, N = 0.9, 10000, 1000
S = math.sqrt(1 - RHO * RHO)
RNG = np.random.default_rng(88)
X = RNG.standard_normal(NCH)
TOT = np.zeros(NCH)
for _ in range(N):
    TOT += X
    X = RHO * X + S * RNG.standard_normal(NCH)
Y = TOT / math.sqrt(N)
EXACT = 1 + 2 * sum((1 - k / N) * RHO ** k for k in range(1, N))
assert abs(EXACT - 18.82) < 0.005
VAR = float(Y.var(ddof=1))
assert abs(VAR - EXACT) < 1.0, VAR
EDGES = np.arange(-15, 16)
CNT, _ = np.histogram(Y, EDGES)
assert CNT.sum() > 0.99 * NCH
DENS = CNT / (NCH * 1.0)


def normal(x, v):
    return np.exp(-x * x / (2 * v)) / math.sqrt(2 * math.pi * v)


ALT = (f"A histogram on bins of width 1 from minus 15 to 15, a wide bell centred at 0 with the height about "
       f"{DENS.max():.3f} at the centre. A solid bell curve, the normal density with variance 19, follows the bars "
       f"closely. A dashed narrow bell, the normal density with variance 1, rises to 0.40 at 0 and is near 0 outside "
       f"minus 3 to 3; it does not fit the bars. The sample variance of the values is {VAR:.2f}.")


@figure("c13-drmc-clt", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def draw(cv):
    sy = 10.0
    cv.axes(-15, 15, 0, 0.42 * sy, xlabel="", ylabel="", xticks=[-15, -10, -5, 0, 5, 10, 15],
            yticks=[0, 0.1 * sy, 0.2 * sy, 0.3 * sy, 0.4 * sy], yticklabels=["0", "0.1", "0.2", "0.3", "0.4"],
            origin=(-15, 0), over=0.6, zero="")
    for a, d in zip(EDGES[:-1], DENS):
        if d > 0:
            cv.region([(a, 0), (a + 1, 0), (a + 1, d * sy), (a, d * sy)], color="series1", edge="series1",
                      width=0.3)
    t = np.linspace(-15, 15, 301)
    cv.curve(np.c_[t, normal(t, 19.0) * sy], color="series2", width=style.CURVE)
    cv.curve(np.c_[t, normal(t, 1.0) * sy], color="series3", width=style.VECTOR, dash="dashed")
