"""P3, Chapter 11, fig:mconv-zero-one. P(M_inf > 1/2 | F_n) in Pólya's urn from one red and one blue ball.

Given R red and B blue balls, the limit has the law Beta(R, B), and P(Beta(R, B) > 1/2) = P(Bin(R + B - 1, 1/2) <=
R - 1). The program tabulates this binomial tail for R + B <= 2002. numpy seed 8 runs twenty urns, and then 10000
more, for 2000 draws. Panel (a) draws the conditional probability for the twenty urns against log10 n. Panel (b)
draws the fraction of the 10000 urns with a conditional probability between 0.01 and 0.99. The program checks the
table against 0.77344 for (5, 3) and that the fraction falls below 0.25 by n = 2000.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 2000
TAIL = []
for n in range(N + 1):
    t = n + 1
    k = np.arange(t + 1)
    logp = np.array([math.lgamma(t + 1) - math.lgamma(i + 1) - math.lgamma(t - i + 1) for i in k]) - t * math.log(2)
    TAIL.append(np.cumsum(np.exp(logp)))


def above(red, n):
    return TAIL[n][red - 1]


assert abs(above(5, 6) - 0.7734375) < 1e-9
TIMES = sorted(set(int(round(10 ** (x / 40))) for x in range(0, int(40 * math.log10(N)) + 1)) | {N})
rng = np.random.default_rng(8)


def run(k):
    red = np.ones(k, dtype=int)
    out = np.empty((k, N + 1))
    out[:, 0] = 0.5
    for n in range(N):
        red += rng.random(k) < red / (n + 2)
        out[:, n + 1] = TAIL[n + 1][red - 1]
    return out


PATHS = run(20)
MANY = run(10000)
OPEN = ((MANY > 0.01) & (MANY < 0.99)).mean(axis=0)
assert OPEN[-1] < 0.25
X1 = math.log10(N)

ALT = ("Two panels on a logarithmic time axis. (a) Twenty paths that start at 0.25 or 0.75 for n = 1 and drift, more "
       "and more slowly, to 0 or to 1. (b) A falling curve for the fraction of urns whose conditional probability is "
       "still between 0.01 and 0.99.")

SER = ["series1", "series2", "series3", "series4", "series5"]
XT = dict(xticks=[0, 1, 2, 3], xticklabels=["1", "10", "100", "1000"])


@figure("p3-mconv-zero-one", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def zero_one(a, b):
    a.axes(0, X1, 0, 1, xlabel="n", ylabel="", yticks=[0.5, 1], over=0.1, zero="", **XT)
    for i in range(20):
        a.curve([(math.log10(n), float(PATHS[i, n])) for n in TIMES], color=SER[i % 5], width=0.6)
    a.caption = r"$\mathbb{P}(M_\infty > \frac12 \mid \mathcal{F}_n)$ in twenty urns"
    b.axes(0, X1, 0, 1, xlabel="n", ylabel="", yticks=[0.5, 1], over=0.1, zero="", **XT)
    b.curve([(math.log10(n), float(OPEN[n])) for n in TIMES], color="series1", width=1.0)
    b.caption = r"the fraction still undecided"
