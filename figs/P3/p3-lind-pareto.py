"""P3, Chapter 7, fig:lind-pareto. Centered sums of Pareto values with P(X > x) = x^{-3/2} and their stable limit.

The values are X = U^{-2/3} for U uniform on (0, 1), with the mean 3 and an infinite variance. Panel (a) draws a
histogram of (S_n - 3n)/n^{2/3} for n = 1000 and 20 000 samples, from numpy's default generator with the seed 20,
against the density of the limit of exr:lind-one-sided-pareto, with the characteristic function
exp(-sqrt(2 pi) |t|^{3/2} (1 + i sgn t)). The inversion formula gives the density
f(x) = (1/pi) int_0^infty exp(-c t^{3/2}) cos(tx + c t^{3/2}) dt with c = sqrt(2 pi), computed with the trapezoid
rule. Panel (b) draws, for m = 10^2, 10^2.25, ..., 10^7, the sample mean (dots) and log10 of the sample variance
(circles) of the first m of 10^7 values with the seed 30. The program checks the median -1.3225 of the limit law,
the fit of the histogram, and that the sample variance keeps growing.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

C = math.sqrt(2 * math.pi)
DT = 0.001
T = np.arange(0, 30, DT)
WT = np.exp(-C * T**1.5)
WT[0] *= 0.5


def limit_density(x):
    return float(np.sum(WT * np.cos(T * x + C * T**1.5)) * DT / math.pi)


LEFT = np.arange(-15, -1.3225, 0.01)
assert abs(sum(limit_density(x) for x in LEFT) * 0.01 - 0.5) < 0.003

N, REPS = 1000, 20_000
rng = np.random.default_rng(20)
SUMS = np.concatenate([(rng.random((1000, N)) ** (-2 / 3)).sum(axis=1) for _ in range(REPS // 1000)])
Z = (SUMS - 3 * N) / N ** (2 / 3)
W = 0.5
EDGES = np.arange(-8, 20 + W / 2, W)
COUNTS, _ = np.histogram(Z, bins=EDGES)
HEIGHTS = COUNTS / (REPS * W)
MIDS = (EDGES[:-1] + EDGES[1:]) / 2
assert max(abs(h - limit_density(m)) for h, m in zip(HEIGHTS, MIDS)) < 0.03
assert abs(float(np.median(Z)) + 1.40) < 0.05

XS = np.arange(1, 10**7 + 1)
rng = np.random.default_rng(30)
V = rng.random(10**7) ** (-2 / 3)
CS, CS2 = np.cumsum(V), np.cumsum(V * V)
LOGM = [2 + j / 4 for j in range(21)]
MEAN, LVAR = [], []
for lg in LOGM:
    m = round(10**lg)
    mu = CS[m - 1] / m
    MEAN.append(float(mu))
    LVAR.append(math.log10(float(CS2[m - 1] / m - mu * mu)))
assert abs(MEAN[-1] - 3) < 0.05 and LVAR[-1] > LVAR[4] + 1 and min(LVAR) > -0.5

ALT = ("Two panels. (a) A skewed histogram over -8 to 20 with its top near -2 and a long right tail, which follows a "
       "solid curve. (b) Against log10 m from 2 to 7, a row of dots that settles at the dashed line 3, and a row of "
       "circles that climbs from about 0 to above 3.")


@figure("p3-lind-pareto", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def pareto(a, b):
    a.axes(-8, 20, 0, 0.17, xlabel="x", ylabel="", xticks=[-5, 0, 5, 10, 15, 20], yticks=[0.05, 0.1, 0.15],
           origin=(-8, 0), over=0.01)
    for x0, x1, h in zip(EDGES[:-1], EDGES[1:], HEIGHTS):
        box = [(float(x0), 0), (float(x0), float(h)), (float(x1), float(h)), (float(x1), 0)]
        a.region(box, color="series1")
        a.path(box, color="series1", width=0.4)
    a.curve([(float(x), limit_density(x)) for x in np.arange(-8, 20.01, 0.05)], color="series2", width=1.0)
    a.caption = r"$(S_n - 3n)/n^{2/3}$, $n = 1000$"
    b.axes(1.8, 7.2, -0.5, 4, xlabel=r"\log_{10} m", ylabel="", xticks=[2, 3, 4, 5, 6, 7], yticks=[0, 1, 2, 3],
           origin=(1.8, -0.5), over=0.2)
    b.segment((1.8, 3), (7.2, 3), color="ink", dash="dashed")
    for lg, mu, lv in zip(LOGM, MEAN, LVAR):
        b.point((lg, mu), color="series1", r=1.2)
        b.point((lg, lv), color="series2", r=1.2, hollow=True)
    b.label((5.5, 3), r"\text{mean}", pos="above", size="footnotesize", color="series1")
    b.label((4.0, LVAR[8]), r"\log_{10} \text{variance}", pos="below right", size="footnotesize", color="series2")
    b.caption = r"the first $m$ values"
