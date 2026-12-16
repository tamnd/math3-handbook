"""P2, Chapter 9, fig:boot-opening (index.md). The sleep data, three bootstrap samples and 2000 bootstrap means.

The data are the ten differences of the sleep data of Student (1908). Each bootstrap sample draws ten values from the
data with replacement (numpy generator, seed 1); a value drawn twice or more is drawn as a stack of dots. The right
panel is the histogram of the means of B = 2000 bootstrap samples (seed 2026), in bins of width 0.1, scaled as a
density. The program checks the mean 1.58 of the data, that every resample repeats some value, and that the
standard deviation of the bootstrap means is within 0.02 of sigma-hat/sqrt(n) = 0.369.
"""

import math
from collections import Counter

import numpy as np

from mhb.figlib import FULL, figure, style

X = np.array([1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4])
N = len(X)
rng = np.random.default_rng(1)
RES = [X[rng.integers(0, N, N)] for _ in range(3)]
MEANS = X[np.random.default_rng(2026).integers(0, N, (2000, N))].mean(axis=1)
assert abs(X.mean() - 1.58) < 1e-12
assert all(max(Counter(np.round(r, 1)).values()) >= 2 for r in RES)
assert abs(MEANS.std(ddof=1) - X.std() / math.sqrt(N)) < 0.02

ALT = ("Left: four rows of dots on a scale from 0 to 5. The top row is the data, ten dots with two at 1.3 and one far "
       "right at 4.6. The three rows below are bootstrap samples: some data values appear as stacks of two or three "
       "dots and others are missing. Right: a histogram of 2000 bootstrap means, from about 0.7 to 3, peaked near "
       "1.5 with a longer right tail, and a dashed line at the data mean 1.58.")


def row(a, vals, y, color):
    for v, k in Counter(np.round(vals, 1)).items():
        for j in range(k):
            a.point((float(v), y + 0.22 * j), color=color, r=1.5)


@figure("p2-boot-opening", size=(FULL, 2.2), panels=2, share=False, ratios=(1.1, 1), aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(-0.2, 6.1, -0.4, 4.3, xlabel="x", ylabel="", xticks=[0, 1, 2, 3, 4, 5], yticks=[], origin=(-0.2, -0.4),
           zero="")
    row(a, X, 3.2, "ink")
    a.label((6.1, 3.2), r"\text{data}", pos="left", size="scriptsize")
    for i, r in enumerate(RES):
        row(a, r, 2.1 - 1.0 * i, "accent")
        a.label((6.1, 2.1 - 1.0 * i), rf"x^{{*{i + 1}}}", pos="left", size="scriptsize")
    edges = np.arange(0.5, 3.31, 0.1)
    h, _ = np.histogram(MEANS, bins=edges)
    d = h / (len(MEANS) * 0.1)
    b.axes(0.5, 3.3, 0, 1.3, xlabel=r"\bar x^*", ylabel="", xticks=[1, 1.5, 2, 2.5, 3], yticks=[0.5, 1],
           origin=(0.5, 0), zero="")
    for x0, x1, hgt in zip(edges, edges[1:], d):
        if hgt > 0:
            b.region([(x0, 0), (x1, 0), (x1, hgt), (x0, hgt)], color="accent", k=0.7, edge="accent",
                     width=style.CTRL)
    b.segment((1.58, 0), (1.58, 1.25), color="ink", width=style.CTRL, dash="dashed")
    b.label((1.58, 1.25), r"\bar x = 1.58", pos="right", size="scriptsize")
