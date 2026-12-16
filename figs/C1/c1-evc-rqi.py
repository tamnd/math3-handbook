"""C1, Chapter 9, fig:evc-rqi. Inverse iteration against the Rayleigh quotient iteration. B is the 5 x 5 symmetric
tridiagonal matrix with diagonal 1, ..., 5 and off-diagonal 1; its eigenvalues are 3 and 3 -+ 1.2077, 3 -+ 2.7462.
Both methods start from x_0 = (1, 1, 0, 0, 0); inverse iteration uses the fixed shift 2.6, whose nearest eigenvalues
are 3 and 1.7923. The program plots the error |R(x_k) - 3| of the Rayleigh quotient. It checks that inverse
iteration gains the factor (0.4 / 0.8077)^2 per step over steps 5 to 14, to within 1 percent, and that the Rayleigh
quotient iteration has error below 1e-6 at step 4 and below 1e-15 at step 5."""

import math

import numpy as np

from _c1 import logaxes
from _evc import inverse, rayleigh, rqi
from mhb.figlib import WIDE, figure

B = np.diag(np.arange(1.0, 6)) + np.eye(5, k=1) + np.eye(5, k=-1)
W = np.linalg.eigvalsh(B)
X0 = np.array([1.0, 1, 0, 0, 0])
K = 14
INV = [abs(rayleigh(B, x) - 3) for x in inverse(B, 2.6, X0, K)]
RQI = [abs(rayleigh(B, x) - 3) for x in rqi(B, X0, 6)]
PRED = ((3 - 2.6) / (2.6 - W[1])) ** 2
assert abs((INV[14] / INV[5]) ** (1 / 9) / PRED - 1) < 0.01, (INV, PRED)
assert RQI[4] < 1e-6 and RQI[5] < 1e-15, RQI
FLOOR = -16

ALT = ("A plot of the error of the Rayleigh quotient against the step k, 0 to 14, on a scale of powers of ten "
       "from 10^-16 to 1. The black curve, inverse iteration with the fixed shift 2.6, falls along a straight line, "
       "gaining a factor of about 4 per step, and reaches about 4 x 10^-9 at step 14. The accent curve, the Rayleigh "
       "quotient iteration, falls slowly for two steps and then plunges: about 10^-2 at step 3, 10^-7 at step 4, "
       "and below 10^-16 at step 5.")


def y(v):
    return max(FLOOR, math.log10(v)) if v > 0 else FLOOR


@figure("c1-evc-rqi", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def plot(c):
    logaxes(c, 0, K, FLOOR, 0.5, xlabel="k", xticks=[0, 2, 4, 6, 8, 10, 12, 14], yticks=[-16, -12, -8, -4, 0],
            xlog=False, xticklabels=["0", "2", "4", "6", "8", "10", "12", "14"], over=0.2)
    c.polyline([(k, y(v)) for k, v in enumerate(INV)], color="ink", width=1.0)
    for k, v in enumerate(INV):
        c.point((k, y(v)), r=1.2, color="ink")
    c.polyline([(k, y(v)) for k, v in enumerate(RQI)], color="accent", width=1.0)
    for k, v in enumerate(RQI):
        c.point((k, y(v)), r=1.4, color="accent", hollow=v < 10.0 ** FLOOR)
    c.label((9, y(INV[9])), "\\text{inverse iteration}, \\sigma = 2.6", pos="above right", size="footnotesize", gap=4)
    c.label((4, y(RQI[4])), "\\text{Rayleigh quotient iteration}", pos="right", size="footnotesize",
            color="accent", gap=5)
