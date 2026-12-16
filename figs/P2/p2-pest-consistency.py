"""P2, Chapter 3, fig:pest-consistency (03-pest-consistency.md). Three paths of the variance estimator sigma-hat^2_n.

Each path draws X_1, X_2, ... from the exponential law with rate 1, whose variance is 1, with a fixed seed, and plots
sigma-hat^2_n, the variance with the divisor n, for n = 2 to 1000. The grey curves are 1 +- 2 sqrt(8/n), from n = 50: the variance of
sigma-hat^2_n is about (mu_4 - sigma^4)/n = 8/n for this law, with fourth central moment mu_4 = 9. The program checks
the moment mu_4 = 9 by numerical integration, and that each path at n = 1000 lies within 0.2 of 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

RUNS, NMAX = 3, 1000
rng = np.random.default_rng(31)
X = rng.exponential(1.0, size=(RUNS, NMAX))
n = np.arange(1, NMAX + 1)
S1 = np.cumsum(X, axis=1)
S2 = np.cumsum(X * X, axis=1)
V = S2 / n - (S1 / n) ** 2      # sigma-hat^2_n
assert (np.abs(V[:, -1] - 1) < 0.2).all()
t = np.linspace(0, 60, 600001)
mu4 = np.trapezoid((t - 1) ** 4 * np.exp(-t), t)
assert abs(mu4 - 9) < 1e-3
COLS = ["series1", "series2", "series3"]
IDX = np.unique(np.concatenate([np.arange(1, 50), np.arange(50, NMAX, 5), [NMAX - 1]]))

ALT = ("Three jagged curves against n from 0 to 1000, the variance estimates of three runs. They start far apart, "
       "between 0.1 and 1, and settle toward the horizontal line at 1, the true variance. Two grey curves above "
       "and below 1 form a funnel that narrows like one over the square root of n.")


K = 400  # n is drawn at n/K, so that both axes have units of the same size


@figure("p2-pest-consistency", size=(FULL, 2.1), aspect="auto", alt=ALT)
def consistency(a):
    a.axes(0, NMAX / K, 0, 2.5, xlabel="n", ylabel=r"\hat\sigma^2_n", xticks=[m / K for m in (250, 500, 750, 1000)],
           xticklabels=["250", "500", "750", "1000"], yticks=[0.5, 1, 1.5, 2], over=0.1, zero="0")
    a.segment((0, 1), (NMAX / K, 1), color="ink", width=style.CTRL, dash="dashed")
    for s in (1, -1):
        a.function(lambda x, s=s: 1 + s * 2 * math.sqrt(8 / (K * x)), 50 / K, NMAX / K, color="muted",
                   width=style.VECTOR)
    for r in range(RUNS):
        a.curve([((i + 1) / K, min(float(V[r, i]), 2.5)) for i in IDX], color=COLS[r], width=style.VECTOR)
