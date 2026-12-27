"""P3, Chapter 11, fig:mconv-strategy. The buy-low strategy on average, with a = -2 and b = 2.

numpy seed 11 draws 10^4 fair walks of 200 steps from 0, all at once, and runs the strategy of fig:mconv-upcrossings
on each. Panel (a) is the histogram of the final gain (H . X)_200, with its sample mean marked; the mean is close to
0 (thm:mart-transform). Panel (b) draws the mean number of upcrossings E[U_n] of the sample every 10 steps against
Doob's bound (E[(S_n + 2)^+] - 2) / 4 of eq:mconv-upcrossing, computed from the binomial law. The program checks that
the sample mean stays below the bound plus 0.02 and prints the values at n = 100 and n = 200.
"""

from math import comb

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(11)
RUNS, N, A, B = 10_000, 200, -2, 2
x = np.zeros(RUNS, dtype=int)
hold = np.zeros(RUNS, dtype=bool)
gain = np.zeros(RUNS, dtype=int)
up = np.zeros(RUNS, dtype=int)
MEANU = [0.0]
for k in range(1, N + 1):
    step = rng.choice([-1, 1], size=RUNS)
    gain += hold * step
    x += step
    done = hold & (x >= B)
    up += done
    hold = (hold & ~done) | (~hold & (x <= A))
    MEANU.append(up.mean())


def bound(n):
    pos = sum(comb(n, j) * max(2 * j - n - A, 0) for j in range(n + 1)) / 2 ** n
    return (pos - max(-A, 0)) / (B - A)


BOUND = [bound(n) for n in range(N + 1)]
assert all(MEANU[n] <= BOUND[n] + 0.02 for n in range(N + 1))
print(f"mean gain {gain.mean():.4f}; n=100: mean U {MEANU[100]:.4f} bound {BOUND[100]:.4f}; "
      f"n=200: mean U {MEANU[200]:.4f} bound {BOUND[200]:.4f}")
VALS, COUNTS = np.unique(gain, return_counts=True)
FREQ = COUNTS / RUNS
GLO, GHI = int(VALS.min()), int(VALS.max())
FTOP = float(FREQ.max()) * 1.1

ALT = ("Two panels. (a) A histogram of gains. The highest bars are at the gains 4, 0, 8 and 12, in this order, with "
       "low bars between them, and a long tail of low bars goes down to losses of about -30; a dashed line marks a "
       "mean close to 0. (b) A rising curve for the bound with dots for the mean count just under it.")


@figure("p3-mconv-strategy", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def strategy(a, b):
    a.axes(GLO - 1, GHI + 1, 0, FTOP, xlabel="g", ylabel="", yticks=(), over=0.4, origin=(GLO - 1, 0), zero="")
    for v, f in zip(VALS, FREQ):
        a.region([(v - 0.4, 0), (v + 0.4, 0), (v + 0.4, f), (v - 0.4, f)], color="series1", edge="series1",
                 width=0.3)
    m = float(gain.mean())
    a.segment((m, 0), (m, FTOP), color="series2", width=0.8, dash="dashed")
    a.caption = r"the final gain $(H \cdot X)_{200}$"
    b.axes(0, 2, 0, 1.2, xlabel="n", ylabel="", xticks=[0.5, 1, 1.5, 2], xticklabels=["50", "100", "150", "200"],
           yticks=[0.5, 1], over=0.05, zero="")
    b.curve([(n / 100, BOUND[n]) for n in range(0, N + 1, 2)], color="series2", width=1.1)
    for n in range(10, N + 1, 10):
        b.point((n / 100, MEANU[n]), color="series1", r=1.4)
    b.caption = r"the mean of $U_n$ and the bound"
