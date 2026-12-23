"""G8, Chapter 11, fig:rsym-mean.

Five positive definite 2 x 2 matrices as ellipses around one centre, with (left) their centre of mass and (right) their
arithmetic mean, with equal weights. The centre of mass comes from the steps x -> exp_x(mean of log_x A_i), 60 times.

The program checks that the sum of the logarithms at the centre of mass is 0 up to 1e-12, that its area is the geometric mean of
the five areas, 0.884 pi, and that the arithmetic mean has the area 1.327 pi.
"""

import math

import numpy as np

from g8rsymkit import ellipse, fun, spd
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

DATA = [(1.8, 0.5, 20), (1.5, 0.6, 75), (1.2, 1.0, 0), (2.2, 0.7, 45), (0.9, 0.4, 130)]
MATS = [spd(*d) for d in DATA]


def mean_log(X):
    r = fun(X, lambda w: w ** -0.5)
    return sum(fun(r @ A @ r, np.log) for A in MATS) / len(MATS)


C = MATS[0]
for _ in range(60):
    h = fun(C, np.sqrt)
    C = h @ fun(mean_log(C), np.exp) @ h
    C = (C + C.T) / 2
assert abs(mean_log(C)).max() < 1e-12
GEO = math.prod(a * b for a, b, _ in DATA) ** 0.2
AREA, ARITH = math.sqrt(np.linalg.det(C)), sum(MATS) / 5
AREA2 = math.sqrt(np.linalg.det(ARITH))
assert abs(AREA - GEO) < 1e-12 and abs(AREA - 0.884) < 5e-4 and abs(AREA2 - 1.327) < 5e-4
assert abs(C - np.array([[0.966216, 0.265062], [0.265062, 0.880919]])).max() < 1e-6
print("centre of mass", C.tolist(), "areas / pi", AREA, AREA2)
ALT = ("Two panels with the same five ellipses in thin lines around one centre. A thick ellipse on the left is smaller and rounder. "
       "The one on the right is larger and longer.")


@figure("g8-rsym-mean", size=(FULL, 2.5), panels=2, share=True, alt=ALT)
def picture(a, b):
    for ax, M, col in ((a, C, "series1"), (b, ARITH, "series2")):
        ax.path(ellipse(M), color=col, width=1.6, closed=True, fill=tint(col, 0.8))
        for A in MATS:
            ax.path(ellipse(A), color="muted", width=0.7, closed=True)
        ax.point((0, 0), r=1.2)
