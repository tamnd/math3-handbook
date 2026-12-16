"""P2, Chapter 7, fig:conj-weights (02-conj-beta-binomial.md). The posterior mean moves from the prior to the data.

Tosses with the true p = 0.3 come from numpy's default_rng(3). From the prior Beta(10, 10) the posterior mean after
k successes in n trials is (10 + k) / (20 + n) = (1 - w_n) 0.5 + w_n k / n with w_n = n / (n + 20). The program asserts
this identity, w_20 = 1/2 and w_200 = 0.91, and draws the band of two posterior standard deviations.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

N = 200
TOSS = (np.random.default_rng(3).random(N) < 0.3).astype(int)
K = np.concatenate([[0], np.cumsum(TOSS)])


def w(n):
    return n / (n + 20)


MEAN, LO, HI = [], [], []
for n in range(N + 1):
    a, b = 10 + K[n], 10 + n - K[n]
    m = a / (a + b)
    if n > 0:
        assert abs(m - ((1 - w(n)) * 0.5 + w(n) * K[n] / n)) < 1e-12
    s = math.sqrt(a * b / ((a + b) ** 2 * (a + b + 1)))
    MEAN.append((n, m))
    LO.append((n, m - 2 * s))
    HI.append((n, m + 2 * s))
assert w(20) == 0.5 and round(w(200), 2) == 0.91

ALT = ("The number of trials n from 0 to 200 across, a probability up. A solid curve starts at 0.5 and falls "
       "towards 0.3, inside a shaded band that narrows. Dots for the running proportion jump about at first and settle "
       "near 0.3. A dashed horizontal line marks 0.3.")


@figure("p2-conj-weights", size=(FULL, 2.1), aspect="auto", alt=ALT)
def weights(a):
    a.axes(0, 205, 0, 1, xlabel="n", ylabel="", xticks=[0, 20, 50, 100, 150, 200], yticks=[0.3, 0.5, 1],
           origin=(0, 0), zero="", over=0.04)
    a.region(HI + LO[::-1], color="accent", k=style.REGION)
    a.segment((0, 0.3), (N, 0.3), color="muted", width=style.CTRL, dash="dashed")
    for n in range(1, N + 1):
        if n <= 30 or n % 4 == 0:
            a.point((n, K[n] / n), color="muted", r=0.9)
    a.curve(MEAN, color="accent", width=style.CURVE)
