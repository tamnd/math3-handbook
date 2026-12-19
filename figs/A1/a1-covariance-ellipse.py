"""A1, Chapter 14, fig:covariance-ellipse. The ellipse of the covariance matrix of the five points.

The centred five points (-3, -3), (-1, -1), (0, 0), (1, 3), (3, 1) of ex:pca-five-points, and the ellipse
x^T S^{-1} x = 1 for S = [[5, 4], [4, 5]], drawn as S^{1/2} (cos t, sin t). Its half-axes are 3 along (1, 1) and 1
along (-1, 1), the square roots of the eigenvalues 9 and 1. The method: the program checks that each drawn point of
the ellipse satisfies x^T S^{-1} x = 1, and checks the eigenvalues.
"""

import math

import numpy as np
from c14kit import FIVE, ellipse, pca

from mhb.figlib import figure

M, S, LAM, W, _ = pca(FIVE)
XC = FIVE - M
assert np.allclose(S, [[5, 4], [4, 5]]) and np.allclose(LAM, [9, 1])
E = ellipse((0, 0), S, 1.0)
SI = np.linalg.inv(S)
assert all(np.isclose(np.asarray(p) @ SI @ np.asarray(p), 1.0) for p in E)
ALT = ("Five points on a grid around the origin, and a tilted ellipse centred at the origin with its long axis along "
       "the line y = x. Two arrows from the origin mark the half-axes: one of length 3 along (1, 1) and one of length "
       "1 along (-1, 1).")


@figure("a1-covariance-ellipse", size=(3.2, 2.7), alt=ALT)
def cov_ellipse(c):
    c.view(-4.2, 4.4, -4.2, 4.4)
    c.axes(-3.8, 3.8, -3.8, 3.8, xlabel="", ylabel="", xticks=[-3, -1, 1, 3], yticks=[-3, -1, 1, 3],
           grid=True, over=0.3, xticklabels=["-3", "-1", "", "3"], yticklabels=["-3", "-1", "", "3"])
    # the ellipse crosses the axes next to the ticks 1, so those two numbers go on the inner side
    c.label((1, 0), "1", pos="above", size="footnotesize", gap=2.6)
    c.label((0, 1), "1", pos="right", size="footnotesize", gap=2.6)
    c.curve(E, color="accent")
    w1, w2 = W[:, 0], np.array([-1.0, 1.0]) / math.sqrt(2)
    c.arrow((0, 0), 3 * w1, color="accent")
    c.label(3 * w1, r"3\,\mathbf{w}_1", pos="above left", color="accent", gap=4.5)
    c.arrow((0, 0), 1 * w2, color="ink", label=r"\mathbf{w}_2", pos="left")
    for p in XC:
        c.point(p, color="ink", r=1.5)
