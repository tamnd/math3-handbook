"""C3, Chapter 1, fig:cond-schatten. The Schatten p-norms of a matrix with singular values 3, 2 and 1, against 1/p.

||A||_(S_p) = (3^p + 2^p + 1^p)^(1/p). At 1/p = 0 it is the spectral norm sigma_1 = 3, at 1/p = 1/2 the Frobenius
norm sqrt 14 = 3.742, and at 1/p = 1 the nuclear norm 6. The Ky Fan k-norms are 3, 5 and 6 for k = 1, 2, 3. The
program checks these values, checks that the curve does not decrease in 1/p, and checks the Frobenius value against
numpy."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

SV = [3.0, 2.0, 1.0]


def schatten(r):
    """The Schatten norm at r = 1/p."""
    if r == 0:
        return max(SV)
    p = 1 / r
    return sum(s ** p for s in SV) ** r


R = np.linspace(0, 1, 201)
VAL = [schatten(r) for r in R]
assert VAL[0] == 3 and abs(VAL[100] - math.sqrt(14)) < 1e-14 and abs(VAL[-1] - 6) < 1e-14
assert all(b >= a for a, b in zip(VAL, VAL[1:])) and VAL[50] < VAL[100] < VAL[150]
assert abs(np.linalg.norm(np.diag(SV), "fro") - math.sqrt(14)) < 1e-14
KYFAN = [sum(SV[:k]) for k in (1, 2, 3)]
assert KYFAN == [3, 5, 6]

ALT = ("A plot of the Schatten norm against 1/p from 0 to 1. The accent curve rises from 3 at 1/p = 0 (the "
       "spectral norm) through the square root of 14 at 1/p = 1/2 (the Frobenius norm) to 6 at 1/p = 1 (the nuclear "
       "norm). Grey dashed lines at heights 3, 5 and 6 mark the Ky Fan norms for k = 1, 2, 3.")


@figure("c3-cond-schatten", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def schatten_fig(c):
    c.axes(0, 1.05, 0, 6.6, xlabel="1/p", ylabel=r"\|A\|_{S_p}", xticks=[0, 0.5, 1], yticks=[1, 2, 3, 4, 5, 6],
           xticklabels=["0", "1/2", "1"], zero="")
    for k, v in enumerate(KYFAN, start=1):
        c.segment((0, v), (1.05, v), color="muted", width=0.5, dash="dashed")
        c.label((1.05, v), f"\\text{{Ky Fan }}{k}", pos="right", size="footnotesize", color="muted", gap=2)
    c.curve(list(zip(R, VAL)), color="accent")
    c.point((0, 3), label=r"\sigma_1", pos="above right", size="footnotesize")
    c.point((0.5, math.sqrt(14)), label=r"\|A\|_F = \sqrt{14}", pos="above left", size="footnotesize")
    c.point((1, 6), label=r"\|A\|_*", pos="below right", size="footnotesize")
