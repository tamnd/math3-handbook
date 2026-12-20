"""P3, Chapter 13, fig:brown-maximum. The maximum of a walk against the law of |B_1|.

numpy seed 8. Panel (a) is a histogram of M_n / sqrt(n) for 20 000 simple random walks of n = 900 steps, with bins of
width 0.2 (six values of M_n each), against the density 2 phi(x) of |B_1| on x >= 0. Panel (b) draws the exact tail P(M_n >= x sqrt(n)) for
n = 100 from the reflection principle, P(M_n >= a) = P(S_n >= a) + P(S_n > a), as dots, against 2(1 - Phi(x)). The
program checks that each bin of (a) up to x = 2.4 is within 0.06 of the mean density on the bin and that each dot of
(b) is within 0.04 of the curve.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(8)
N, REPS = 900, 20000
MX = np.empty(REPS)
for i in range(0, REPS, 2000):
    s = np.cumsum(rng.choice([-1, 1], size=(2000, N)), axis=1)
    MX[i:i + 2000] = np.maximum(s.max(axis=1), 0)
H = np.bincount((MX // 6).astype(int), minlength=17)[:17]
EDGES = np.arange(18) * 0.2
DENS = H / (REPS * 0.2)


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


for k in range(12):
    lo, hi = EDGES[k], EDGES[k + 1]
    mean = 2 * (Phi(hi) - Phi(lo)) / 0.2
    assert abs(DENS[k] - mean) < 0.06
n = 100
P = [math.comb(n, u) / 2 ** n for u in range(n + 1)]
S = {2 * u - n: p for u, p in enumerate(P)}
TAIL = []
for a in range(0, 31, 2):
    ge = sum(p for x, p in S.items() if x >= a)
    gt = sum(p for x, p in S.items() if x > a)
    TAIL.append((a / 10, ge + gt))
for x, t in TAIL:
    assert abs(t - min(1.0, 2 * (1 - Phi(x)))) < 0.04

ALT = ("Two panels. (a) A histogram of the scaled maximum, highest at zero and falling off by x = 3, with the "
       "half-normal density curve over it. (b) Dots for the exact tail of the maximum of a walk of 100 steps, "
       "falling from 1 at zero, on a smooth decreasing curve.")


@figure("p3-brown-maximum", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def maximum(a, b):
    a.axes(0, 3.4, 0, 0.9, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[0.4, 0.8], over=0.15)
    for k, d in enumerate(DENS):
        lo, hi = float(EDGES[k]), float(EDGES[k + 1])
        a.region([(lo, 0), (hi, 0), (hi, float(d)), (lo, float(d))], color="series1", edge="series1", width=0.3)
    a.function(lambda x: 2 * math.exp(-x * x / 2) / math.sqrt(2 * math.pi), 0, 3.4, color="series2", width=0.9)
    a.caption = r"$M_n/\sqrt{n}$, $n = 900$, against $2\varphi(x)$"
    b.axes(0, 3.2, 0, 1.05, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[0.5, 1], over=0.15)
    b.function(lambda x: 2 * (1 - Phi(x)), 0, 3.2, color="series2", width=0.9)
    for x, t in TAIL:
        b.point((x, t), color="series1", r=1.3)
    b.caption = r"$\mathbb{P}(M_n \ge x\sqrt{n})$, $n = 100$"
