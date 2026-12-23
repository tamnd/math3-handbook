"""N12, Chapter 6, fig:qfrm-fem. Linear finite elements for the first Dirichlet eigenvalue.

(a) The mesh of width 1/4 on the L-shape (-1, 1)^2 minus [0, 1] x [-1, 0]: squares cut by the diagonal "/", and the
33 mesh points inside. (b) The errors lambda_l - lambda_1 for l = 1/8, ..., 1/128 on the L-shape and on the unit
square, on log-log axes, with lines of slopes 4/3 and 2. The eigenvalues are the output of TestTable in
examples/N12/forms (FirstEigenvalue with tolerance 1e-12); the exact values are 9.6397238440 (L-shape, from the
literature) and 2 pi^2 (square). The program checks the count of mesh points and the observed rates.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

M = 4
L = 1 / M


def inside(i, j):
    return 0 < i < 2 * M and 0 < j < 2 * M and not (i >= M and j <= M)


NODES = [(-1 + i * L, -1 + j * L) for j in range(2 * M + 1) for i in range(2 * M + 1) if inside(i, j)]
assert len(NODES) == 33
CELLS = [(i, j) for j in range(2 * M) for i in range(2 * M) if not (i >= M and j < M)]
assert len(CELLS) == 48

MS = [8, 16, 32, 64, 128]
LSHAPE = [9.916549, 9.728373, 9.669817, 9.650416, 9.643657]
SQUARE = [20.505545, 19.929790, 19.786792, 19.751101, 19.742182]
EL = [v - 9.6397238440 for v in LSHAPE]
ES = [v - 2 * math.pi ** 2 for v in SQUARE]
assert all(e > 0 for e in EL + ES)
RL = [math.log2((LSHAPE[k] - LSHAPE[k + 1]) / (LSHAPE[k + 1] - LSHAPE[k + 2])) for k in range(3)]
RS = [math.log2((SQUARE[k] - SQUARE[k + 1]) / (SQUARE[k + 1] - SQUARE[k + 2])) for k in range(3)]
assert all(abs(r - 2) < 0.011 for r in RS)
assert all(RL[k] > RL[k + 1] > 4 / 3 for k in range(2)) and round(RL[0], 2) == 1.68 and round(RL[-1], 2) == 1.52
LX = [math.log10(1 / m) for m in MS]

ALT = ("Two panels. (a) The L-shape cut into small squares of side 1/4, each split by a diagonal from lower left "
       "to upper right, with dots at the 33 mesh points inside. (b) Log-log axes, mesh width from 1/128 to 1/8 "
       "across and error from 0.001 to 1 up. The square's errors fall on a straight line of slope 2. The "
       "L-shape's errors start lower than the square's but fall more slowly and end above them, "
       "along a slightly bent line whose "
       "slope drops from 1.68 towards 4/3; a short reference line of slope 4/3 and one of slope 2 are drawn.")


@figure("n12-qfrm-fem", size=(FULL, 2.6), panels=2, aspect="auto", share=False, alt=ALT)
def fem(a, b):
    a.aspect = "equal"
    for i, j in CELLS:
        x, y = -1 + i * L, -1 + j * L
        a.polygon([(x, y), (x + L, y), (x + L, y + L), (x, y + L)], color="muted", width=0.4)
        a.segment((x, y), (x + L, y + L), color="muted", width=0.4)
    a.polygon([(-1, -1), (0, -1), (0, 0), (1, 0), (1, 1), (-1, 1)], color="ink", width=0.9)
    for p in NODES:
        a.point(p, color="series1", r=1.3)
    a.caption = r"mesh $\ell = \frac14$"
    b.axes(-2.25, -0.8, -3.1, 0.15, xlabel=r"\ell", ylabel="", origin=(-2.25, -3.1),
           xticks=[LX[4], LX[2], LX[0]],
           xticklabels=[r"$\frac1{128}$", r"$\frac1{32}$", r"$\frac18$"],
           yticks=[-3, -2, -1, 0], yticklabels=[r"$10^{-3}$", r"$10^{-2}$", r"$10^{-1}$", r"$1$"], over=0.06)
    b.path(list(zip(LX, np.log10(ES))), color="series2", width=1.0)
    b.path(list(zip(LX, np.log10(EL))), color="series1", width=1.0)
    for x, e1, e2 in zip(LX, EL, ES):
        b.point((x, math.log10(e1)), color="series1", r=1.3)
        b.point((x, math.log10(e2)), color="series2", r=1.3)
    x0, x1 = LX[4], LX[2]
    y0 = math.log10(EL[4]) + 0.35
    b.segment((x0, y0), (x1, y0 + 4 / 3 * (x1 - x0)), color="muted", dash="dashed")
    b.label((x1, y0 + 4 / 3 * (x1 - x0)), r"\tfrac43", pos="above left", size="scriptsize", color="muted", gap=1)
    y2 = math.log10(ES[4]) - 0.35
    b.segment((x0, y2), (x1, y2 + 2 * (x1 - x0)), color="muted", dash="dashed")
    b.label((x1, y2 + 2 * (x1 - x0)), r"2", pos="right", size="scriptsize", color="muted", gap=2)
    b.label((LX[0], math.log10(EL[0])), r"\text{L-shape}", pos="below right", size="scriptsize", color="series1",
            gap=3)
    b.label((LX[0], math.log10(ES[0])), r"\text{square}", pos="above left", size="scriptsize",
            color="series2", gap=2)
    b.caption = r"error $\lambda_\ell - \lambda_1$"
