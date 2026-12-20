"""D4, Chapter 1, fig:fmm-mean. A count with a mean far from zero can still be zero.

The edges of K_17 are colored red or blue at random, and X counts the monochromatic copies of K_4, with mean
C(17, 4) 2^-5 = 74.375. Panel (a) draws the red edges of the Paley coloring, where ij is red when j - i is a nonzero
square modulo 17. Panel (b) is numpy seed 2: it draws 2000 random colorings and plots the histogram of X in bins of
width 10, with the mean as a dashed line, and a dot at 0 for the Paley coloring. The program checks the mean, that
the sample mean is within 3 of it, that the Paley coloring has no monochromatic K_4, and that no sample has X = 0.
"""

import math
from fractions import Fraction
from itertools import combinations

import numpy as np

from mhb.figlib import FULL, figure

N = 17
EDGES = {e: i for i, e in enumerate(combinations(range(N), 2))}
QUADS = np.array([[EDGES[e] for e in combinations(q, 2)] for q in combinations(range(N), 4)])
MEAN = Fraction(math.comb(N, 4), 2 ** 5)
assert MEAN == Fraction(595, 8)

SQ = {x * x % N for x in range(1, N)}
assert len(SQ) == 8 and (N - 1) in SQ
PALEY = np.array([1 if (j - i) % N in SQ else 0 for (i, j) in EDGES])


def count(col):
    s = col[..., QUADS].sum(axis=-1)
    return ((s == 0) | (s == 6)).sum(axis=-1)


assert count(PALEY) == 0
rng = np.random.default_rng(2)
SAMPLES = 2000
X = count(rng.integers(0, 2, size=(SAMPLES, len(EDGES))))
assert abs(X.mean() - float(MEAN)) < 3 and X.min() > 0
BINS = np.bincount(X // 10, minlength=19)[:19] / SAMPLES
assert X.max() < 190 and BINS.max() < 0.25
POS = [(math.sin(2 * math.pi * i / N), math.cos(2 * math.pi * i / N)) for i in range(N)]

ALT = ("Two panels. (a) Seventeen dots on a circle joined by the 68 red edges of the Paley coloring. (b) A histogram "
       "of the number of monochromatic K_4 in 2000 random colorings of K_17: a hump between about 30 and 170 around "
       "a dashed line at the mean 74.375, and a single dot at 0 for the Paley coloring.")


@figure("d4-fmm-mean", size=(FULL, 2.4), panels=2, share=False, aspect="auto", ratios=(1, 1.6), alt=ALT)
def mean(a, b):
    for (i, j), k in EDGES.items():
        if PALEY[k]:
            a.segment(POS[i], POS[j], color="series2", width=0.45)
    for p in POS:
        a.point(p, r=1.8)
    a.caption = "red edges of the Paley coloring"
    b.axes(0, 19, 0, 10, xlabel="X", ylabel="", xticks=[0, 5, 10, 15], xticklabels=["0", "50", "100", "150"],
           yticks=[4, 8], yticklabels=["0.1", "0.2"], over=0.6)
    for i, f in enumerate(BINS):
        if f > 0:
            h = 40 * f
            b.region([(i, 0), (i + 1, 0), (i + 1, h), (i, h)], color="series1", edge="series1", width=0.5)
    m = float(MEAN) / 10
    b.segment((m, 0), (m, 10.3), color="series2", dash="dashed", width=0.8)
    b.label((m, 10.3), r"\mathbb{E}X = 74.375", pos="above right", size="footnotesize")
    b.point((0, 0), r"\text{Paley}", pos="above right", color="series3", r=2.4)
    b.caption = "fraction of colorings in each bin of width 10"
