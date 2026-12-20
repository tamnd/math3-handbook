"""P3, Chapter 12, fig:mkv-order-statistics. Given N_1 = 10, the arrivals of a Poisson process are uniform.

numpy seed 14 draws Poisson processes of rate 10 on [0, 1] from exponential gaps and keeps a run only when
N_1 = 10. Panel (a) draws the arrivals of the first 8 kept runs as rows of dots. Panel (b) pools the arrivals of
10000 kept runs into a histogram with bins of width 0.05, against the uniform density 1. The program prints the
acceptance rate and the Kolmogorov distance of the pooled arrivals to the uniform law, and checks that the
distance is below 0.01.
"""

import numpy as np

from mhb.figlib import FULL, figure

LAM, N, KEEP = 10.0, 10, 10000
rng = np.random.default_rng(14)

KEPT, TRIED = [], 0
while len(KEPT) < KEEP:
    TRIED += 1
    t = np.cumsum(rng.exponential(1 / LAM, 60))
    assert t[-1] > 1
    t = t[t <= 1]
    if len(t) == N:
        KEPT.append(t)
POOL = np.sort(np.concatenate(KEPT))
M = len(POOL)
KS = max(np.abs(np.arange(1, M + 1) / M - POOL).max(), np.abs(np.arange(M) / M - POOL).max())
assert KS < 0.01
EDGES = np.linspace(0, 1, 21)
DENS = np.histogram(POOL, EDGES)[0] / (M * 0.05)

if __name__ == "__main__":
    print(f"accepted {KEEP / TRIED:.4f} of {TRIED} runs; Kolmogorov distance {KS:.4f}")

ALT = ("Two panels. (a) Eight rows of ten dots each, scattered over the interval from 0 to 1 with no pattern. "
       "(b) A histogram of all the arrival times of 10000 such rows, flat at height close to 1, with a dashed "
       "line at 1.")


@figure("p3-mkv-order-statistics", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def order_statistics(a, b):
    a.axes(0, 1, 0, 9, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=(), over=0.04, origin=(0, 0), zero="")
    for i, t in enumerate(KEPT[:8]):
        y = 8 - i
        a.segment((0, y), (1, y), color="muted", width=0.4)
        for s in t:
            a.point((float(s), float(y)), color="series1", r=1.6)
    a.caption = r"eight runs with $N_1 = 10$"
    b.axes(0, 1, 0, 1.3, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.04)
    for lo, hi, d in zip(EDGES[:-1], EDGES[1:], DENS):
        b.region([(lo, 0), (hi, 0), (hi, float(d)), (lo, float(d))], color="series1", edge="series1", width=0.3)
    b.segment((0, 1), (1, 1), color="series2", width=0.8, dash="dashed")
    b.caption = r"pooled arrivals of $10\,000$ runs"
