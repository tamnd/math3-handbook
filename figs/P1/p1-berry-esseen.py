"""P1, Chapter 11, fig:clt-berry-esseen. The largest distance between the distribution function of a standardized sum
and Phi, against n, on log scales.

Three laws: the coin (Bernoulli 1/2), the Bernoulli law with p = 0.1, and the exponential law with the mean 1. For the
two Bernoulli laws the distance is computed exactly at the jumps of the binomial distribution function. For the
exponential law the sum has a gamma law, with P(S_n <= x) = P(Poisson(x) >= n), and the distance is the largest one on
a grid of 4001 points in [-6, 8]. The dashed lines are the Berry-Esseen bounds 0.4748 rho / (sigma^3 sqrt n), with
rho / sigma^3 = 1, 2.733 and 2.415. The program checks the values of sqrt(n) times the distance at n = 1000 that the
caption quotes: 0.399, 0.841 and 0.133.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

C = 0.4748
LG = np.array([math.lgamma(k + 1) for k in range(1001)])


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def d_bernoulli(n, p):
    q, s, F, d = 1 - p, math.sqrt(n * p * (1 - p)), 0.0, 0.0
    k = np.arange(n + 1)
    pmf = np.exp(LG[n] - LG[k] - LG[n - k] + k * math.log(p) + (n - k) * math.log(q))
    for j in range(n + 1):
        z = (j - n * p) / s
        d = max(d, abs(F - Phi(z)))
        F += pmf[j]
        d = max(d, abs(F - Phi(z)))
    return d


def d_exponential(n):
    d, ks = 0.0, np.arange(n)
    for z in np.linspace(-6, 8, 4001):
        x = n + math.sqrt(n) * z
        F = 0.0 if x <= 0 else 1 - np.exp(-x + ks * math.log(x) - LG[ks]).sum()
        d = max(d, abs(F - Phi(z)))
    return d


RATIO = {"coin": 1.0, "p01": 0.09 * 0.82 / 0.027, "exp": 12 / math.e - 2}
assert abs(RATIO["p01"] - 2.733) < 1e-3 and abs(RATIO["exp"] - 2.415) < 1e-3
NS = np.unique(np.round(np.logspace(0, 3, 40)).astype(int))
DIST = {
    "coin": [d_bernoulli(n, 0.5) for n in NS],
    "p01": [d_bernoulli(n, 0.1) for n in NS],
    "exp": [d_exponential(n) for n in NS],
}
for key, want in (("coin", 0.399), ("p01", 0.841), ("exp", 0.133)):
    assert NS[-1] == 1000 and abs(DIST[key][-1] * math.sqrt(1000) - want) < 1e-3
    assert all(d <= C * RATIO[key] / math.sqrt(n) for n, d in zip(NS, DIST[key]))

ALT = ("Log scales: the distance against n from 1 to 1000. Three solid curves fall like straight lines of slope "
       "minus one half: the Bernoulli law with p = 0.1 on top, the coin in the middle and the exponential law at the "
       "bottom. Each has a dashed line of the same colour above it, its Berry-Esseen bound.")


@figure("p1-berry-esseen", size=(FULL, 2.5), aspect="auto", alt=ALT)
def berry_esseen(a):
    a.axes(0, 3.45, -2.6, 0.3, xlabel=r"\log_{10} n", ylabel="", xticks=[0, 1, 2, 3], yticks=[-2, -1, 0],
           xticklabels=["1", "10", "100", "1000"], yticklabels=["0.01", "0.1", "1"], origin=(0, -2.6), zero="",
           over=0.05)
    x = np.log10(NS)
    for i, (key, name) in enumerate((("p01", r"p = 0.1"), ("coin", r"\text{coin}"), ("exp", r"\text{exponential}"))):
        col = f"series{i + 1}"
        a.curve(list(zip(x, np.log10(DIST[key]))), color=col, width=style.VECTOR)
        a.segment((0, math.log10(C * RATIO[key])), (3, math.log10(C * RATIO[key]) - 1.5), color=col,
                  width=style.CONSTR, dash="dashed")
        a.label((3, math.log10(DIST[key][-1])), name, pos="right", size="scriptsize", color=col)
