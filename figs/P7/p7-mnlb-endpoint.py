"""P7, Chapter 8, fig:mnlb-endpoint. The local mean and the local line for g(x) = (1 + x)^2 at the points i/1000 without errors,
with h = 0.2 and the kernel 3(1 - u^2)/4. The program computes the largest errors at the ends and inside.
"""

import numpy as np

from mhb.figlib import FULL, figure

N, H = 1000, 0.2
X = np.arange(1, N + 1) / N
G = (1 + X) ** 2


def fit(x, degree):
    u = (X - x) / H
    k = 0.75 * np.maximum(0, 1 - u * u)
    design = u[:, None] ** np.arange(degree + 1)
    return float(np.linalg.solve(design.T @ (design * k[:, None]), design.T @ (k * G))[0])


XS = [0.02 * i for i in range(51)]
MEAN = [(x, fit(x, 0)) for x in XS]
LINE = [(x, fit(x, 1)) for x in XS]


def error(curve, inside):
    return max(abs(y - (1 + x) ** 2) for x, y in curve if (H <= x <= 1 - H) == inside)


assert abs(MEAN[0][1] - 1.16) < 5e-3 and abs(MEAN[-1][1] - 3.71) < 5e-3
assert error(MEAN, False) > 0.15 and error(MEAN, True) < 0.02 and error(LINE, False) < 0.01 and error(LINE, True) < 0.01
ALT = ("Two pictures of the interval from 0 to 1 with the same dashed curve, which rises from 1 to 4. (a) The solid curve covers "
       "the dashed one in the middle. At the left end it is higher, at 1.16, and at the right end it is lower, at 3.71. "
       "(b) The solid curve covers the dashed one everywhere.")


@figure("p7-mnlb-endpoint", size=(0.95 * FULL, 1.95), panels=2, share=False, aspect="auto", alt=ALT)
def endpoint(*panels):
    for c, curve in zip(panels, (MEAN, LINE)):
        c.axes(0, 1, 0, 4.4, xlabel="x", ylabel="", xticks=[0.2, 0.8, 1], yticks=[1, 2, 3, 4], over=0.06, zero="0")
        c.curve(curve)
        c.curve([(x, (1 + x) ** 2) for x in XS], color="ink", width=0.9, dash="dashed")
