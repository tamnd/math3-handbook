"""P1, Chapter 13, fig:antithetic. Antithetic pairs for the estimate of E[e^U] = e - 1.

Panel (a): 300 pairs (e^U, e^{1-U}), from numpy's default generator with the seed 13. They lie on the falling curve
y = e / x, so a large first value comes with a small second value: the correlation is -0.968. Panel (b): the
histograms of 2000 estimates, each from 100 uniform numbers: the plain mean of 100 values e^U (wide), and the mean of
50 antithetic pairs (narrow). Both are centred at e - 1 = 1.7183 (the dashed line). The program checks the
correlation and the standard deviations of the two kinds of estimates, 0.0492 and 0.0088 within 10 percent, which
the text computes from the variances 0.2420 and 0.0039 per pair.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

RNG = np.random.default_rng(13)
U = RNG.random(300)
A, B = np.exp(U), np.exp(1 - U)
TRUE = math.e - 1
VAR = (math.e ** 2 - 1) / 2 - TRUE ** 2
COV = math.e - TRUE ** 2
RHO = COV / VAR
VPAIR = (VAR + COV) / 2
assert abs(VAR - 0.2420) < 5e-5 and abs(VPAIR - 0.0039) < 5e-5 and abs(RHO + 0.9677) < 5e-4, (VAR, VPAIR, RHO)
PLAIN = np.exp(RNG.random((2000, 100))).mean(axis=1)
V = RNG.random((2000, 50))
ANTI = ((np.exp(V) + np.exp(1 - V)) / 2).mean(axis=1)
assert abs(PLAIN.std() / math.sqrt(VAR / 100) - 1) < 0.1 and abs(ANTI.std() / math.sqrt(VPAIR / 50) - 1) < 0.1
assert abs(math.sqrt(VAR / 100) - 0.0492) < 5e-5 and abs(math.sqrt(VPAIR / 50) - 0.0088) < 5e-5
W = 0.005
EDGES = np.arange(1.55, 1.8875, W)
HP = np.histogram(PLAIN, bins=EDGES)[0] / (2000 * W)
HA = np.histogram(ANTI, bins=EDGES)[0] / (2000 * W)

ALT = ("Two panels. (a) 300 dots on a falling curve from (1, e) to (e, 1): when one coordinate is large the other "
       "is small. (b) Two histograms centred on a dashed line at 1.718: a low wide one, and a tall narrow one for "
       "the antithetic estimates.")


@figure("p1-antithetic", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def antithetic(a, b):
    a.axes(0.9, 2.85, 0.9, 2.85, xlabel="e^U", ylabel="e^{1-U}", xticks=[1, 2], yticks=[1, 2], origin=(0.9, 0.9),
           zero="", over=0.0)
    a.function(lambda x: math.e / x, 1, math.e, color="muted", width=style.CONSTR)
    for x, y in zip(A, B):
        a.point((x, y), color="accent", r=0.9)
    a.caption = r"pairs $(e^U, e^{1-U})$"
    b.axes(1.55, 1.89, 0, 50, xlabel="", ylabel="", xticks=[1.6, 1.7, 1.8], yticks=(), origin=(1.55, 0), zero="",
           over=0.0)
    for lo, h in zip(EDGES, HP):
        b.polygon([(lo, 0), (lo + W, 0), (lo + W, h), (lo, h)], fill="light", color="muted", width=style.CONSTR)
    for lo, h in zip(EDGES, HA):
        b.path([(lo, 0), (lo, h), (lo + W, h), (lo + W, 0)], color="accent", width=style.VECTOR)
    b.segment((TRUE, 0), (TRUE, 50), color="ink", dash="dashed", width=style.CTRL)
    b.label((1.745, 40), r"antithetic", pos="right", color="accent", size="footnotesize", math=False)
    b.label((1.80, 10), r"plain", pos="right", color="muted", size="footnotesize", math=False)
    b.caption = "2000 estimates from 100 numbers each"
