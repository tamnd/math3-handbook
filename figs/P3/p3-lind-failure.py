"""P3, Chapter 7, fig:lind-failure. The array with one heavy term converges to a mixture of two normal laws.

The row n has n fair signs times 1/(2 sqrt n) and one fair sign times sqrt(3)/2. With T_n the sum of the small terms,
S_n = T_n + (sqrt 3 / 2) eta, and T_n = (2B - n)/(2 sqrt n) with B binomial(n, 1/2). Panel (a) draws the exact
distribution function of S_1000 on a grid of step 0.005, the limit mixture (1/2) N(-sqrt3/2, 1/4) + (1/2) N(sqrt3/2,
1/4) (solid) and Phi (dashed). Panel (b) draws the density of the mixture, the standard normal density (dashed), and
a histogram of 10^5 values of S_1000 from numpy's default generator with the seed 1. The bins have the width 4/sqrt n,
so that each bin holds exactly 4 atoms of each of the two lattices. The program checks the distances 0.1200, 0.0921
and 0.0830 from Phi on the grid of step 0.01 for n = 10, 100 and 1000.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R3 = math.sqrt(3) / 2


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def normal(x, m=0.0, s=1.0):
    return math.exp(-((x - m) / s) ** 2 / 2) / (s * math.sqrt(2 * math.pi))


def mixture_cdf(x):
    return 0.5 * (Phi((x - R3) / 0.5) + Phi((x + R3) / 0.5))


def mixture_pdf(x):
    return 0.5 * (normal(x, -R3, 0.5) + normal(x, R3, 0.5))


def exact_cdf(n):
    lg = [math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) - n * math.log(2) for k in range(n + 1)]
    c = np.cumsum(np.exp(lg))

    def pt(y):
        k = math.floor((2 * math.sqrt(n) * y + n) / 2 + 1e-9)
        return 0.0 if k < 0 else (1.0 if k >= n else float(c[k]))

    return lambda x: 0.5 * (pt(x - R3) + pt(x + R3))


GRID = [-4 + j * 0.01 for j in range(801)]
DIST = []
for n in (10, 100, 1000):
    f = exact_cdf(n)
    DIST.append(round(max(abs(f(x) - Phi(x)) for x in GRID), 4))
assert DIST == [0.12, 0.0921, 0.083]
F1000 = exact_cdf(1000)

N, REPS = 1000, 100_000
rng = np.random.default_rng(1)
SAMPLE = (2 * rng.binomial(N, 0.5, REPS) - N) / (2 * math.sqrt(N)) + R3 * rng.choice([-1.0, 1.0], REPS)
W = 4 / math.sqrt(N)
EDGES = np.arange(-3.0 + 0.5 / math.sqrt(N), 3.0, W)
COUNTS, _ = np.histogram(SAMPLE, bins=EDGES)
HEIGHTS = COUNTS / (REPS * W)
MIDS = (EDGES[:-1] + EDGES[1:]) / 2
assert max(abs(h - mixture_pdf(m)) for h, m in zip(HEIGHTS, MIDS)) < 0.05
assert abs(float(np.var(SAMPLE)) - 1) < 0.02

ALT = ("Two panels over -3 to 3. (a) A dashed S-shaped normal curve, and a solid curve with a flat part near the "
       "middle, which the fine staircase of S_1000 follows. (b) A histogram with two humps near -0.87 and 0.87 and a "
       "dip at 0, which follows a solid curve with two modes, against a dashed bell with one mode.")


@figure("p3-lind-failure", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def failure(a, b):
    a.axes(-3, 3, 0, 1.05, xlabel="x", ylabel="", xticks=[-2, 0, 2], yticks=[0.5, 1], origin=(-3, 0), over=0.05)
    a.function(Phi, -3, 3, n=301, color="ink", width=0.7, dash="dashed")
    a.function(mixture_cdf, -3, 3, n=301, color="series2", width=1.2)
    a.polyline([(x, F1000(x)) for x in np.linspace(-3, 3, 1201)], color="series1", width=0.6)
    a.caption = "distribution functions"
    b.axes(-3, 3, 0, 0.55, xlabel="x", ylabel="", xticks=[-2, 0, 2], yticks=[0.2, 0.4], origin=(-3, 0), over=0.03)
    for x0, x1, h in zip(EDGES[:-1], EDGES[1:], HEIGHTS):
        box = [(float(x0), 0), (float(x0), float(h)), (float(x1), float(h)), (float(x1), 0)]
        b.region(box, color="series1")
        b.path(box, color="series1", width=0.4)
    b.function(mixture_pdf, -3, 3, n=301, color="series2", width=1.0)
    b.function(normal, -3, 3, n=301, color="ink", width=0.7, dash="dashed")
    b.caption = "densities"
