"""C3, Chapter 9, fig:cit-richardson. The eigenvalues 1 - alpha lambda of the Richardson matrix I - alpha A for the
5-point matrix of the 7 by 7 grid, whose eigenvalues lie in [4 - 4 cos(pi/8), 4 + 4 cos(pi/8)] = [0.304, 7.696],
for alpha = 0.15, 0.25 and 0.28.

The program checks the end points of the spectrum against numpy and the spectral radii 0.954, 0.924 (the best
step 2/(lambda_min + lambda_max) = 1/4) and 1.155."""

import math

import numpy as np

from _cit import five_point
from mhb.figlib import WIDE, figure

LAM = np.linalg.eigvalsh(five_point(7))
LO, HI = 4 - 4 * math.cos(math.pi / 8), 4 + 4 * math.cos(math.pi / 8)
assert abs(LAM[0] - LO) < 1e-12 and abs(LAM[-1] - HI) < 1e-12 and round(LO, 3) == 0.304 and round(HI, 3) == 7.696
AL = (0.15, 0.25, 0.28)
RHO = [max(abs(1 - a * LO), abs(1 - a * HI)) for a in AL]
assert [round(r, 3) for r in RHO] == [0.954, 0.924, 1.155]
assert 2 / (LO + HI) == 0.25

ALT = ("Three horizontal number lines from -1.3 to 1.1, each with the interval from -1 to 1 marked and the 49 "
       "eigenvalues of I - alpha A as dots. For alpha = 0.15 the dots fill -0.154 to 0.954, off centre. For "
       "alpha = 0.25 they fill -0.924 to 0.924, symmetric about 0. For alpha = 0.28 the leftmost dots lie at "
       "-1.155, outside the interval.")


@figure("c3-cit-richardson", size=(WIDE, 1.9), aspect="auto", alt=ALT)
def richardson(c):
    for row, (a, r) in enumerate(zip(AL, RHO)):
        y = -row
        c.segment((-1.3, y), (1.15, y), color="muted", width=0.4)
        c.segment((-1, y), (1, y), color="accent", width=1.6)
        for t in (-1, 0, 1):
            c.tick((t, y), length=3, color="muted")
        for lam in LAM:
            c.point((1 - a * lam, y), r=1.3, color="ink")
        c.label((-1.3, y), rf"\alpha = {a}", pos="left", size="footnotesize", gap=4)
        c.label((1.15, y), rf"\rho = {r:.3f}", pos="right", size="footnotesize", gap=4)
    for t in (-1, 0, 1):
        c.label((t, -2), str(t), pos="below", size="footnotesize", color="muted", gap=4)
