"""P1, Chapter 10, fig:lln-monte-carlo-pi. Estimating pi from uniform points in the unit square.

Panel (a): the first 1000 points of a run drawn with a fixed seed, with the quarter disc x^2 + y^2 <= 1. Panel (b):
the estimate 4 times the fraction inside against log10 n for n from 100 to 100000, with the Hoeffding band
+- 4 (ln 40 / (2n))^(1/2) of alg:monte-carlo at the risk 0.05. The program checks that 4 times the fraction of the
first 1000 points is 3.168, that the band contains pi for each n from 100 to 100000, and that the final estimate
is 3.14244.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

N, N0, SHOW = 100000, 100, 1000
rng = np.random.default_rng(1952)
XY = rng.random((N, 2))
INS = (XY ** 2).sum(axis=1) <= 1
n = np.arange(1, N + 1)
EST = 4 * np.cumsum(INS) / n
HALF = 4 * np.sqrt(math.log(40) / (2 * n))
assert 4 * INS[:SHOW].sum() / SHOW == 3.168
assert (np.abs(EST[N0 - 1:] - math.pi) < HALF[N0 - 1:]).all()
assert abs(EST[-1] - 3.14244) < 1e-9
IDX = np.unique(np.round(np.logspace(2, 5, 600)).astype(int)) - 1
LO, HI = 2.5, 3.8

ALT = ("Two panels. (a) A unit square full of dots, with a quarter circle from the top left corner to the bottom "
       "right corner; the dots inside it are dark and the dots outside are grey. (b) A wiggly curve against the "
       "logarithm of n from 100 to 100000, settling at a horizontal line at pi, with a tinted band around it that "
       "narrows and always covers the line.")


@figure("p1-monte-carlo-pi", size=(FULL, 2.5), panels=2, share=False, aspect="auto", ratios=(1, 1.6), alt=ALT)
def monte_carlo_pi(a, b):
    a.axes(0, 1, 0, 1, xlabel="x", ylabel="y", xticks=[1], yticks=[1], origin=(0, 0), over=0.08)
    a.segment((1, 0), (1, 1), color="light", width=style.GRID)
    a.segment((0, 1), (1, 1), color="light", width=style.GRID)
    for (x, y), inside in zip(XY[:SHOW], INS[:SHOW]):
        a.point((x, y), color="accent" if inside else "muted", r=0.55)
    a.arc((0, 0), 1, 0, 90, color="ink", width=style.VECTOR)
    a.caption = "1000 points"
    b.axes(2, 5, LO, HI, xlabel=r"\log_{10} n", ylabel="", xticks=[2, 3, 4, 5], yticks=[2.6, 3, 3.4, 3.8],
           xticklabels=["100", "1000", r"10^4", r"10^5"], origin=(2, LO), zero="", over=0.06)
    x = np.log10(IDX + 1)
    up = np.clip(EST[IDX] + HALF[IDX], LO, HI)
    dn = np.clip(EST[IDX] - HALF[IDX], LO, HI)
    b.region(list(zip(x, up)) + list(zip(x[::-1], dn[::-1])), color="accent", k=0.85)
    b.segment((2, math.pi), (5, math.pi), color="ink", width=style.CONSTR)
    b.label((5, math.pi), r"\pi", pos="right", size="footnotesize")
    b.curve(list(zip(x, EST[IDX])), color="accent", width=style.VECTOR)
    b.caption = "the estimate"
