"""P2, Chapter 2, fig:sdist-slutsky (08-sdist-large-samples.md). The studentized mean of exponential samples.

The method: with the seed 1, 40000 samples of size n = 5, 20, 80 from the exponential law with the mean 1, in this
order, and T = sqrt(n)(mean - 1)/S. The curves are the empirical distribution functions of the 40000 values of T,
evaluated on a grid of 401 points of [-4, 3]. The program checks the largest distances 0.16, 0.07, 0.03 from Phi
(over all jumps) and P(T <= -1.96) = 0.09 for n = 20, the numbers of the text.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

RNG = np.random.default_rng(1)
NS = [5, 20, 80]
COLORS = ["series1", "series2", "series3"]
TS = []
for n in NS:
    x = RNG.exponential(1, (40000, n))
    TS.append(np.sort(math.sqrt(n) * (x.mean(1) - 1) / x.std(1, ddof=1)))


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


for t, d in zip(TS, [0.16, 0.07, 0.03]):
    p = np.array([Phi(v) for v in t])
    hi = np.arange(1, len(t) + 1) / len(t)
    assert round(max(np.abs(hi - p).max(), np.abs(hi - 1 / len(t) - p).max()), 2) == d
assert round(float(np.mean(TS[1] <= -1.96)), 2) == 0.09
GRID = np.linspace(-4, 3, 401)

ALT = ("Three empirical distribution functions and a dashed normal one on x from -4 to 3. All rise from 0 to 1. The "
       "curve for n = 5 is far above the normal one on the left, with a long left tail; the curves for n = 20 and "
       "n = 80 come closer to the dashed curve.")


@figure("p2-sdist-slutsky", size=(FULL, 2.2), aspect="auto", alt=ALT)
def slutsky(c):
    c.axes(-4, 3, 0, 1.05, xlabel="t", ylabel="", xticks=[-4, -3, -2, -1, 0, 1, 2, 3], yticks=[0.25, 0.5, 0.75, 1],
           origin=(-4, 0), zero="")
    c.function(Phi, -4, 3, n=300, color="ink", width=0.8, dash="dashed")
    for n, t, col in zip(NS, TS, COLORS):
        c.curve([(g, np.searchsorted(t, g, side="right") / len(t)) for g in GRID], color=col,
                width=1.2 if n == 5 else 0.8)
    for i, (n, col) in enumerate(zip(NS, COLORS)):
        y = 0.9 - 0.12 * i
        c.segment((-3.9, y), (-3.5, y), color=col, width=1.2 if n == 5 else 0.8)
        c.label((-3.5, y), rf"n = {n}", pos="right", color=col, size="footnotesize")
    c.label((1.2, Phi(1.2)), r"\Phi", pos="below right", size="footnotesize")
