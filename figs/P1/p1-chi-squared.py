"""P1, Chapter 6, fig:cl-chi-squared. Chi-squared densities, and a simulation of a sum of squares of normals.

Panel (a): the chi-squared densities x^{k/2-1} e^{-x/2} / (2^{k/2} Gamma(k/2)) for k = 1, 2, 3 and 6. Panel (b): a
histogram of 20000 values of Z_1^2 + Z_2^2 + Z_3^2, with Z_i independent standard normal (numpy, seed 2026), scaled
to the area 1, under the chi-squared density with k = 3. The program checks the sample mean (near 3) and the sample
variance (near 6), and that each bar is within 0.02 of the mean of the density over its bin.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style


def chi2(k):
    c = 1 / (2 ** (k / 2) * math.gamma(k / 2))
    return lambda x: c * x ** (k / 2 - 1) * math.exp(-x / 2) if x > 0 else 0.0


rng = np.random.default_rng(2026)
S = (rng.standard_normal((20000, 3)) ** 2).sum(axis=1)
assert abs(S.mean() - 3) < 0.06 and abs(S.var() - 6) < 0.3
W = 0.5
EDGES = np.arange(0, 12 + W, W)
COUNTS, _ = np.histogram(S, bins=EDGES)
HEIGHTS = COUNTS / (len(S) * W)
f3 = chi2(3)
for j, h in enumerate(HEIGHTS):
    xs = np.linspace(EDGES[j], EDGES[j + 1], 51)
    assert abs(h - np.mean([f3(x) for x in xs])) < 0.02

ALT = ("Two panels. (a) Four curves on 0 to 12: one that falls from infinity at 0, a decaying exponential curve "
       "that starts at one half, a hump with its peak at 1 and a lower hump with its peak at 4. (b) Bars of a "
       "histogram of simulated sums of three squared normals, which follow a hump-shaped curve closely.")


@figure("p1-chi-squared", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def chi_squared(a, b):
    a.function(chi2(1), 0.03, 12, n=400, ymax=0.8, color="muted", width=style.VECTOR, dash="dashed")
    a.function(chi2(2), 0, 12, color="muted", width=style.VECTOR)
    a.function(chi2(3), 0, 12, color="accent", width=style.VECTOR, dash="dashed")
    a.function(chi2(6), 0, 12, color="accent", width=style.CURVE)
    a.label((0.25, chi2(1)(0.25)), r"k = 1", pos="right", size="scriptsize")
    a.label((0.3, chi2(2)(0.3)), r"k = 2", pos="above right", size="scriptsize")
    a.label((1.4, chi2(3)(1.4)), r"k = 3", pos="above right", size="scriptsize")
    a.label((5.5, chi2(6)(5.5)), r"k = 6", pos="above right", size="scriptsize")
    a.axes(0, 12, 0, 0.8, xlabel="x", ylabel="", xticks=[2, 4, 6, 8, 10, 12], yticks=[0.25, 0.5, 0.75], zero="0")
    a.caption = r"$\chi^2(k)$"
    for j, h in enumerate(HEIGHTS):
        x0, x1 = EDGES[j], EDGES[j + 1]
        b.polygon([(x0, 0), (x1, 0), (x1, h), (x0, h)], fill="accent!25", color="ink", width=style.GRID)
    b.function(f3, 0, 12, color="accent", width=style.CURVE)
    b.axes(0, 12, 0, 0.8, xlabel="x", ylabel="", xticks=[2, 4, 6, 8, 10, 12], yticks=[0.25], zero="0")
    b.caption = r"$Z_1^2 + Z_2^2 + Z_3^2$, 20000 samples"
