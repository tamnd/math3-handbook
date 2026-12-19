"""P3, Chapter 6, fig:chf-opening. The empirical characteristic function of 10 000 Cauchy values against exp(-|t|).

The sample is 10 000 standard Cauchy values tan(pi (U - 1/2)) from numpy's default generator with the seed 1. Panel
(a) draws the real part of the empirical characteristic function (1/n) sum cos(t x_j) at 81 points of [-5, 5], with
the exact characteristic function exp(-|t|). Panel (b) draws the imaginary part (1/n) sum sin(t x_j), whose exact
value is 0, with the band of width 1/sqrt(n) = 0.01 on each side. The program checks that the largest gap is below
0.05 in each panel.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 10_000
X = np.tan(np.pi * (np.random.default_rng(1).random(N) - 0.5))
TS = np.linspace(-5, 5, 81)
RE = [float(np.mean(np.cos(t * X))) for t in TS]
IM = [float(np.mean(np.sin(t * X))) for t in TS]
assert max(abs(r - math.exp(-abs(t))) for t, r in zip(TS, RE)) < 0.05
assert max(abs(v) for v in IM) < 0.05
B = 1 / math.sqrt(N)

ALT = ("Two panels over t from -5 to 5. (a) A peaked curve exp(-|t|) with its top 1 at t = 0, and 81 dots of the "
       "sample that lie on it. (b) 81 dots that stay in a narrow band around the line 0.")


@figure("p3-chf-opening", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(-5, 5, 0, 1.05, xlabel="t", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.5, 1], origin=(-5, 0),
           over=0.5)
    a.function(lambda t: math.exp(-abs(t)), -5, 5, n=401, color="series2", width=0.8)
    for t, r in zip(TS, RE):
        a.point((float(t), r), color="series1", r=0.9)
    a.caption = r"real part, with $e^{-\lvert t \rvert}$"
    b.axes(-5, 5, -0.05, 0.05, xlabel="t", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[-0.04, 0, 0.04],
           origin=(-5, -0.05), over=0.02)
    b.segment((-5, 0), (5, 0), color="ink", dash="dashed")
    b.region([(-5, -B), (5, -B), (5, B), (-5, B)], color="series2")
    for t, v in zip(TS, IM):
        b.point((float(t), v), color="series1", r=0.9)
    b.caption = "imaginary part"
