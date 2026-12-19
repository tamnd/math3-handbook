"""P3, Chapter 9, fig:cexp-random-bias. Coins with a uniform random bias U.

numpy seed 5 draws five biases U and 500 tosses of each coin. Panel (a) draws S_n/n for n = 1, ..., 500 and the
biases (dashed). Panel (b) takes the first coin and draws the beta density
(n + 1)!/(s! (n - s)!) u^s (1 - u)^(n - s) of U given the first n tosses, for n = 0, 5, 50, with s = S_n. The program
checks that each fraction S_500/500 lies within 0.07 of its bias, and that each density integrates to 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(5)
U = rng.uniform(size=5)
N = 500
TOSS = rng.uniform(size=(5, N)) < U[:, None]
FRAC = np.cumsum(TOSS, axis=1) / np.arange(1, N + 1)
assert all(abs(FRAC[i, -1] - U[i]) < 0.07 for i in range(5))
assert max(U) - min(U) > 0.3


def beta(n, s):
    c = math.lgamma(n + 2) - math.lgamma(s + 1) - math.lgamma(n - s + 1)
    return lambda u: math.exp(c + (s * math.log(u) if s else 0) + ((n - s) * math.log(1 - u) if n - s else 0))


NS = [0, 5, 50]
SS = [int(TOSS[0, :n].sum()) for n in NS]
GRID = (np.arange(4000) + 0.5) / 4000
for n, s in zip(NS, SS):
    assert abs(sum(beta(n, s)(u) for u in GRID) / 4000 - 1) < 1e-3
TOP = max(beta(n, s)(u) for n, s in zip(NS, SS) for u in GRID)

ALT = ("Two panels. (a) Five jagged curves of the fraction of heads against n, each settling at its own dashed "
       "horizontal level between 0 and 1. (b) Three densities on the unit interval: flat at 1, then a broad bump, "
       "then a narrow peak near a dashed vertical line at the bias of the coin.")

SER = ["series1", "series2", "series3", "series4", "series5"]


@figure("p3-cexp-random-bias", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def random_bias(a, b):
    a.axes(0, 5, 0, 1, xlabel="n", ylabel="", xticks=[1, 2, 3, 4, 5],
           xticklabels=["100", "200", "300", "400", "500"], yticks=[0.5, 1], over=0.1)
    for i in range(5):
        a.curve([((n + 1) / 100, float(FRAC[i, n])) for n in range(N)], color=SER[i], width=0.7)
        a.segment((0, float(U[i])), (5, float(U[i])), color=SER[i], width=0.5, dash="dashed")
    a.caption = r"$S_n/n$ for five coins"
    ymax = math.ceil(TOP)
    b.axes(0, 1, 0, ymax, xlabel="u", ylabel="", xticks=[0.5, 1], yticks=list(range(1, ymax + 1)), over=0.05)
    for n, s, col in zip(NS, SS, SER[:3]):
        b.curve([(float(u), beta(n, s)(u)) for u in GRID[::20]], color=col, width=0.9)
    b.segment((float(U[0]), 0), (float(U[0]), ymax), color="muted", width=0.6, dash="dashed")
    for n, s, col in zip(NS, SS, SER[:3]):
        u = 0.1 if n == 0 else (0.9 if n == 5 else s / n)
        if n:
            b.label((u, beta(n, s)(u)), f"n = {n}", pos="above right" if n < 50 else "left", size="footnotesize", color=col)
        else:
            b.label((u, 1), "n = 0", pos="above", size="footnotesize", color=col)
    b.caption = r"the law of $U$ given the tosses"
