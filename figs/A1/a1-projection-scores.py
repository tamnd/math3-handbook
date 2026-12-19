"""A1, Chapter 14, fig:projection-scores. The scores are the coordinates along the principal direction.

The centred five points of ex:pca-five-points and the line of w_1 = (1, 1)/sqrt 2. Each point is joined to its
projection z_{i1} w_1. The first scores are (-6, -2, 0, 4, 4)/sqrt 2 = -3 sqrt 2, -sqrt 2, 0, 2 sqrt 2, 2 sqrt 2,
and the joining segments have the lengths |z_{i2}| = 0, 0, 0, sqrt 2, sqrt 2. The method: c14kit.pca computes the
scores, and the program checks them against these values and checks that each segment is perpendicular to w_1.
"""

import math

import numpy as np
from c14kit import FIVE, pca

from mhb.figlib import figure, style

M, S, LAM, W, Z = pca(FIVE)
XC = FIVE - M
r2 = math.sqrt(2)
assert np.allclose(Z[:, 0], np.array([-6, -2, 0, 4, 4]) / r2)
assert np.allclose(np.abs(Z[:, 1]), [0, 0, 0, r2, r2])
w1 = W[:, 0]
FEET = [z * w1 for z in Z[:, 0]]
assert all(np.isclose((p - f) @ w1, 0) for p, f in zip(XC, FEET))
ALT = ("Five points around the origin and a line through the origin at 45 degrees. Three points lie on the line. "
       "The two points (1, 3) and (3, 1) lie off it, on opposite sides, and short segments drop from each to the "
       "same foot on the line at (2, 2). The feet are marked with small hollow dots.")


@figure("a1-projection-scores", size=(3.7, 2.7), alt=ALT)
def scores(c):
    c.view(-4.0, 4.3, -4.0, 4.3)
    c.axes(-3.7, 3.7, -3.7, 3.7, xlabel="", ylabel="", xticks=[-3, -1, 1, 3], yticks=[-3, -1, 1, 3], over=0.3,
           zero="")
    c.line(-3.9 * w1, 3.9 * w1, color="accent", width=style.CURVE)
    c.label(3.6 * w1, r"\mathbf{w}_1", pos="below right", color="accent")
    for p, f, z in zip(XC, FEET, Z[:, 0]):
        if np.linalg.norm(p - f) > 1e-9:
            c.segment(p, f, color="muted", width=style.CTRL, dash="dashed")
            c.right_angle(f, p, 3.0 * w1)
        c.point(f, color="accent", hollow=True, r=2.2)
        c.point(p, color="ink", r=1.5)
    c.label(FEET[0], r"z_{11} = -3\sqrt2", pos="below right", size="footnotesize")
    c.label(FEET[3], r"z_{41} = z_{51} = 2\sqrt2", pos="left", size="footnotesize", gap=7, halo=True)  # it crosses the y axis
