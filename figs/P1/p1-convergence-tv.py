"""P1, Chapter 12, fig:convergence-tv. The total variation distance to the stationary law, on a log scale.

Panel (a): the weather chain from each of its three states, n = 0 to 25. The distances fall along lines of slope
log10 lambda, with lambda = (3 + sqrt 3)/10 = 0.4732 the second eigenvalue of P (dashed: lambda^n). Panel (b): the
Ehrenfest chain with three balls from the state 0 (circles), which has period 2 and whose distance stays at 1/2, and
its lazy version (P + I)/2 (dots), which is aperiodic and whose distance falls like (2/3)^n. The program checks the
values the text quotes: 0.01196, 2.837e-4 and 1.597e-7 from sunny at n = 5, 10 and 20; 1/2 for the Ehrenfest chain at
every n >= 2; and 8/81 for the lazy chain at n = 5.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

W = np.array([[0.7, 0.2, 0.1], [0.3, 0.4, 0.3], [0.2, 0.3, 0.5]])
WPI = np.array([21, 13, 12]) / 46
LAM = (3 + math.sqrt(3)) / 10
assert np.isclose(sorted(np.linalg.eigvals(W).real)[1], LAM)
E = np.array([[0, 1, 0, 0], [1 / 3, 0, 2 / 3, 0], [0, 2 / 3, 0, 1 / 3], [0, 0, 1, 0]])
EPI = np.array([1, 3, 3, 1]) / 8
LAZY = (E + np.eye(4)) / 2
NMAX = 25


def tv(P, pi, start):
    mu, out = np.eye(len(P))[start], []
    for _ in range(NMAX + 1):
        out.append(0.5 * np.abs(mu - pi).sum())
        mu = mu @ P
    return out


DW = [tv(W, WPI, s) for s in range(3)]
DE, DL = tv(E, EPI, 0), tv(LAZY, EPI, 0)
assert all(abs(DW[0][n] / v - 1) < 5e-4 for n, v in ((5, 0.01196), (10, 2.837e-4), (20, 1.597e-7)))
assert all(abs(DE[n] - 0.5) < 1e-12 for n in range(2, NMAX + 1)) and abs(DL[5] - 8 / 81) < 1e-12
COLORS = ["series1", "series2", "series3"]
ALT = ("Two panels on a log scale from 1 down to 10 to the minus 8. (a) Three rows of dots, from sunny, cloudy and "
       "rainy, falling along parallel straight lines next to a dashed line. (b) A row of circles that stays level "
       "at one half, and a row of dots that falls along a straight line.")


def grid(c, lo):
    c.axes(0, NMAX + 1, lo, 0.3, xlabel="n", ylabel="", xticks=[0, 5, 10, 15, 20, 25], yticks=[], origin=(0, lo),
           zero="", over=0.0)
    for k in range(lo + 1, 1):
        if k % 2 == 0:
            c.segment((0, k), (NMAX, k), color="light", width=style.GRID)
            c.label((0, k), rf"10^{{{k}}}" if k else "1", pos="left", size="footnotesize")


@figure("p1-convergence-tv", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def convergence(a, b):
    grid(a, -9)
    a.function(lambda n: n * math.log10(LAM), 0, NMAX, color="ink", width=style.CONSTR, dash="dashed")
    for d, col in zip(DW, COLORS, strict=True):
        for n in range(NMAX + 1):
            if d[n] > 1e-9:
                a.point((n, math.log10(d[n])), color=col, r=1.3)
    a.label((15, 15 * math.log10(LAM)), r"\lambda^n", pos="above right", size="footnotesize")
    a.caption = "weather chain, three starts"
    grid(b, -6)
    for n in range(NMAX + 1):
        b.point((n, math.log10(DE[n])), color="series2", r=1.5, hollow=True)
        b.point((n, math.log10(DL[n])), color="series1", r=1.3)
    b.label((12, math.log10(0.5)), "period 2", pos="below", color="series2", size="footnotesize", math=False)
    b.label((14, math.log10(DL[14])), "lazy", pos="above right", color="series1", size="footnotesize", math=False)
    b.caption = "Ehrenfest chain and its lazy version"
