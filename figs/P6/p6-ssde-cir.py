"""P6, Chapter 5, fig:ssde-cir. Paths of the equation of Cox, Ingersoll and Ross with kappa = theta = 1 from 1.

Five paths on [0, 5] with 2000 steps of length h for sigma = 1 and for sigma = 2, each step drawn from the exact
transition law: given X_t = x, the value X_{t + h} is c times a noncentral chi-square variable with 4 kappa theta /
sigma^2 degrees of freedom and the noncentrality x e^{-kappa h}/c, where c = sigma^2 (1 - e^{-kappa h})/(4 kappa).
The generator is numpy's default one with the seed 59. The program checks the mean e^{-h} x + 1 - e^{-h} of one
step against a sample, that the paths of (a) stay above 0.02, and that every path of (b) comes below 10^-3 and later
rises above 0.5.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _itof import thin

RNG = np.random.default_rng(59)
STEPS, TMAX = 2000, 5.0
H = TMAX / STEPS
T = np.linspace(0, TMAX, STEPS + 1)


def cir(sigma, count):
    c = sigma ** 2 * -math.expm1(-H) / 4
    df = 4 / sigma ** 2
    x = np.empty((count, STEPS + 1))
    x[:, 0] = 1.0
    for k in range(STEPS):
        x[:, k + 1] = c * RNG.noncentral_chisquare(df, x[:, k] * math.exp(-H) / c)
    return x


SAMPLE = 0.25 * -math.expm1(-H) * RNG.noncentral_chisquare(4.0, math.exp(-H) / (0.25 * -math.expm1(-H)), 200000)
assert abs(SAMPLE.mean() - 1) < 4 * SAMPLE.std() / math.sqrt(200000)
A, B = cir(1.0, 5), cir(2.0, 5)
assert A.min() > 0.02 and A.max() < 4.5 and B.max() < 6
for p in B:
    first = int(np.argmax(p < 1e-3))
    assert p[first] < 1e-3 and p[first:].max() > 0.5

ALT = ("Two panels. The first one shows five ragged paths that start at 1 and wander between about LOWA and "
       "HIGHA, dipping toward 0 but staying clearly above it. The second one shows five rougher paths that start at "
       "1, fall to 0 again and again, lie flat along it for short stretches and climb away from it, reaching up to "
       "about HIGHB.")
ALT = ALT.replace("LOWA", f"{A.min():.1f}").replace("HIGHA", f"{A.max():.1f}").replace("HIGHB", f"{B.max():.0f}")

COLORS = ("series1", "series2", "series3", "series4", "series5")


@figure("p6-ssde-cir", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def cir_figure(a, b):
    for c, x, top in ((a, A, 4.5), (b, B, 6)):
        c.axes(0, 5, 0, top, xlabel="t", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[1, 2, 3, 4] if top < 5 else
               [1, 2, 3, 4, 5], over=0.12)
        for p, color in zip(x, COLORS):
            c.curve(thin(T, p, 250), color=color, width=0.45)
