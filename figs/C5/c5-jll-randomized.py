"""C5, Chapter 10, fig:jll-randomized. The randomized range finder of C3 on the centred 1797 by 1024 matrix of the
bitmaps, for rank k = 10 and the oversampling p = 0, 1, ..., 20. For each of 20 Gaussian test matrices of 30
columns (seed 15, drawn one after another) and each p, Q is an orthonormal basis of the first k + p columns of
A Omega, and the error is ||A - Q Q^T A||_F. The figure shows the error over the least error of rank 10 (Chapter 3)
for each draw as a dot and their mean as a line, with the bound (1 + k/(p - 1))^(1/2) of Halko, Martinsson and Tropp
for p >= 9, dashed. The program checks the least error, the norm of A, the mean ratios and the bounds of the text."""

import math

import numpy as np

from _jll import Rng, bitmaps, principal, range_errors
from mhb.figlib import FULL, figure

X, _ = bitmaps()
XC, VALS, _ = principal(X)
OPT = math.sqrt(VALS[10:].sum())
assert [round(OPT, 1), round(math.sqrt(VALS.sum()), 1)] == [343.4, 497.4]
r = Rng(15)
E = np.array([np.sqrt(range_errors(r, XC, 30)) for _ in range(20)])[:, 9:] / OPT
MEAN = E.mean(0)
assert [round(MEAN[p], 3) for p in (0, 5, 10, 20)] == [1.235, 1.164, 1.109, 1.03]


def bound(p):
    return math.sqrt(1 + 10 / (p - 1))


assert [round(bound(p), 3) for p in (5, 10, 20)] == [1.871, 1.453, 1.235]
assert round(bound(9), 2) == 1.5 and E.min() > 1 and E.max() < 1.3
assert all(MEAN[p] < bound(p) for p in range(2, 21))

ALT = ("A plot of the error ratio against the oversampling p from 0 to 20, from 1 to 1.5. The dots of the 20 draws "
       "form a narrow band around the mean line, which falls from 1.24 at p = 0 to 1.03 at p = 20. The dashed "
       "bound falls from 1.5 at p = 9 to 1.24 at p = 20, well above the data.")


@figure("c5-jll-randomized", size=(FULL, 2.2), aspect="auto", alt=ALT)
def randomized(c):
    c.axes(-0.5, 20.5, 1, 1.5, xlabel="p", ylabel="", xticks=[5, 10, 15, 20], yticks=[1.1, 1.2, 1.3, 1.4, 1.5],
           origin=(-0.5, 1), zero="1", over=0.04)
    for p in range(21):
        for v in E[:, p]:
            c.point((p, v), color="muted", r=0.8)
    c.path(list(enumerate(MEAN)), color="accent", width=0.9)
    c.path([(p / 4, bound(p / 4)) for p in range(36, 81)], color="ink", width=0.8, dash="dashed")
    c.label((13, bound(13)), r"\sqrt{1 + k/(p - 1)}", pos="above right", size="scriptsize")
    c.label((14, MEAN[14]), "mean of 20 draws", pos="above", color="accent", size="scriptsize", math=False, gap=6)
