"""P3, Chapter 11, fig:mconv-not-l1. The fair walk stopped at its first visit to 1.

numpy seed 5 draws twenty fair walks for 400 steps, each stopped when it first reaches 1, and then 10000 more.
Panel (a) draws the twenty stopped paths. Panel (b) draws, for the 10000 walks, the fraction stopped by time n and
the mean of X_n. The program checks the fraction at n = 400 against 1 - P(S_400 = 0) = 0.9601 within 0.01, and that
the mean stays within 0.8 of 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(5)
N = 400


def stopped(k):
    s = np.concatenate([np.zeros((k, 1)), np.cumsum(rng.choice([-1, 1], size=(k, N)), axis=1)], axis=1)
    hit = np.maximum.accumulate(s >= 1, axis=1)
    return np.where(hit, 1.0, s), hit


PATHS, _ = stopped(20)
MANY, HIT = stopped(10000)
FRAC = HIT.mean(axis=0)
MEAN = MANY.mean(axis=0)
EXACT = 1 - math.comb(N, N // 2) / 2 ** N
assert abs(FRAC[-1] - EXACT) < 0.01 and np.abs(MEAN).max() < 0.8
LO = 5 * math.floor(PATHS.min() / 5) - 2

ALT = ("Two panels. (a) Twenty walks: most climb to 1 early and stay there as flat lines, while a few wander far "
       "below 0. (b) A curve that rises fast towards 1 for the fraction stopped, and a flat noisy curve at 0 for the "
       "mean.")

SER = ["series1", "series2", "series3", "series4", "series5"]


@figure("p3-mconv-not-l1", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def not_l1(a, b):
    a.axes(0, 4, LO, 3, xlabel="n", ylabel="X_n", xticks=[1, 2, 3, 4], xticklabels=["100", "200", "300", "400"],
           over=0.2, origin=(0, LO), zero="")
    a.segment((0, 0), (4, 0), color="light", width=0.4)
    for i in range(20):
        a.curve([(n / 100, float(PATHS[i, n])) for n in range(0, N + 1, 2)], color=SER[i % 5], width=0.5)
    a.caption = r"twenty stopped walks"
    b.axes(0, 4, -0.5, 1, xlabel="n", ylabel="", xticks=[1, 2, 3, 4], xticklabels=["100", "200", "300", "400"],
           yticks=[-0.5, 0, 0.5, 1], over=0.1, origin=(0, -0.5), zero="")
    b.segment((0, 0), (4, 0), color="light", width=0.4)
    b.curve([(n / 100, float(FRAC[n])) for n in range(0, N + 1, 2)], color="series1", width=1.0)
    b.curve([(n / 100, float(MEAN[n])) for n in range(0, N + 1, 2)], color="series2", width=0.8)
    b.label((2.5, float(FRAC[250])), r"\text{fraction stopped}", pos="below", size="footnotesize",
            color="series1")
    b.label((2.5, 0.12), r"\text{mean of } X_n", pos="above", size="footnotesize", color="series2")
    b.caption = r"$10\,000$ stopped walks"
