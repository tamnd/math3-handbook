"""T3, Chapter 9, fig:anex-weyl. The size of the sum of e(n^2 a) over n <= 60 as a function of a.

The program checks the values at 0, 1/2, 1/3 and 1/4 and that the peaks away from 0, 1/4, 1/3 and their mirror images
are lower."""

from math import sqrt

import numpy as np

from _anex import e
from mhb.figlib import FULL, figure

N, M = 60, 4800
A = np.arange(M + 1) / M
n = np.arange(1, N + 1)
S = np.abs(np.array([e((n * n * k % M) / M).sum() for k in range(M + 1)]))
assert abs(S[0] - 60) < 1e-9 and S[M // 2] < 1e-9
assert abs(S[M // 3] - 20 * sqrt(3)) < 1e-9 and abs(S[M // 4] - 30 * sqrt(2)) < 1e-9
far = np.min([np.abs(A - x) for x in (0, 1 / 4, 1 / 3, 2 / 3, 3 / 4, 1)], axis=0) > 0.005
print("highest other value", S[far].max(), "at", A[far][S[far].argmax()], "mean square", (S[:-1] ** 2).mean())
assert S[far].max() < 20 * sqrt(3) and abs((S[:-1] ** 2).mean() - 60) < 1
ALT = ("A graph over 0 to 1 with many narrow peaks, the same from both ends. The height is 60 at 0 and 1, 42 at 1/4 and 3/4, "
       "35 at 1/3 and 2/3, and lower at the fractions with denominators 5, 7 and 8. At 1/2 the value is 0. Between the "
       "peaks the graph stays near a dashed line at the height 7.75.")


@figure("t3-anex-weyl", size=(FULL, 2.3), aspect="auto", alt=ALT)
def weyl(c):
    c.axes(0, 1, 0, 60, xlabel=r"\alpha", ylabel="", xticks=[1 / 5, 1 / 4, 1 / 3, 2 / 5, 1 / 2, 3 / 5, 2 / 3, 3 / 4, 4 / 5, 1],
           xticklabels=[r"\frac15", r"\frac14", r"\frac13", r"\frac25", r"\frac12", r"\frac35", r"\frac23", r"\frac34",
                        r"\frac45", "1"], yticks=[20, 40, 60], over=0.03, zero="0")
    c.curve(list(zip(A, S)), color="series1", width=0.5)
    c.segment((0, sqrt(N)), (1, sqrt(N)), color="series2", width=0.9, dash="dashed")
