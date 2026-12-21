"""C5, Chapter 10, fig:jll-subspace. The 1599 red wines of Cortez and others (examples/C5/data/winequality-red.csv)
with the design matrix [1 X] of the 11 measurements and the quality y. U is an orthonormal basis of the column space
of [1 X y], of dimension d = 13. S is the first m rows of one 800 by 1599 Gaussian matrix (seed 17), divided by
sqrt(m). The figure shows the 13 singular values of S U for m = 20, 40, ..., 800, with the curves 1 - sqrt(13/m)
and 1 + sqrt(13/m) of Gordon's theorem, dashed. The program checks the extreme singular values and the distortions
at m = 200 and m = 800 of the text, the Gordon values at m = 200 and the row count 3030 of the theorem."""

import math

import numpy as np

from _jll import Rng, gaussian, wine
from mhb.figlib import FULL, figure

X, Y = wine()
U, _ = np.linalg.qr(np.column_stack([X, Y]))
assert U.shape == (1599, 13)
SU = gaussian(Rng(17), 800, 1599) @ U
MS = list(range(20, 801, 20))
SV = np.array([np.linalg.svd(SU[:m], compute_uv=False) / math.sqrt(m) for m in MS])
at = MS.index


def eps(m):
    s = SV[at(m)]
    return max(1 - s.min() ** 2, s.max() ** 2 - 1)


assert [round(SV[at(200)].min(), 3), round(SV[at(200)].max(), 3), round(eps(200), 3)] == [0.784, 1.216, 0.479]
assert [round(SV[at(800)].min(), 3), round(SV[at(800)].max(), 3), round(eps(800), 3)] == [0.873, 1.087, 0.238]
assert [round(1 - math.sqrt(13 / 200), 3), round(1 + math.sqrt(13 / 200), 3)] == [0.745, 1.255]
assert math.ceil(24 / 0.5 ** 2 * (13 * math.log(9) + math.log(2 / 0.1))) == 3030
assert SV.max() < 2 and SV.min() > 0.1
HI = np.array([1 + math.sqrt(13 / m) for m in MS])
LO = np.array([1 - math.sqrt(13 / m) for m in MS])
assert (SV[:, 0] < HI).all()
assert [m for m, g in zip(MS, HI - SV[:, 0]) if g < 0.005] == [20, 120]
assert [m for m, s, lo in zip(MS, SV[:, 12], LO) if s < lo] == [780]

ALT = ("A plot of 13 singular values against m from 20 to 800. At m = 20 they spread from about 0.3 to 1.8. The "
       "spread narrows as m grows, to between 0.87 and 1.09 at m = 800. Two dashed curves, 1 plus and 1 minus "
       "the square root of 13/m, enclose the largest and the least singular values, drawn thick, for all m but 780.")


@figure("c5-jll-subspace", size=(FULL, 2.3), aspect="auto", alt=ALT)
def subspace(c):
    c.axes(0, 820, 0, 2, xlabel="m", ylabel="", xticks=[200, 400, 600, 800], yticks=[0.5, 1, 1.5, 2], over=0.05)
    for j in range(1, 12):
        c.path(list(zip(MS, SV[:, j])), color="muted", width=0.3)
    c.path(list(zip(MS, SV[:, 0])), color="accent", width=0.9)
    c.path(list(zip(MS, SV[:, 12])), color="accent", width=0.9)
    ms = range(20, 801, 5)
    c.path([(m, 1 + math.sqrt(13 / m)) for m in ms], color="ink", width=0.7, dash="dashed")
    c.path([(m, 1 - math.sqrt(13 / m)) for m in ms], color="ink", width=0.7, dash="dashed")
    c.label((600, 1 + math.sqrt(13 / 600)), r"1 + \sqrt{d/m}", pos="above", size="scriptsize", gap=3)
    c.label((600, 1 - math.sqrt(13 / 600)), r"1 - \sqrt{d/m}", pos="below", size="scriptsize", gap=3)
