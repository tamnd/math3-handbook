"""C5, Chapter 3, fig:eym-outlier. Fifty simulated points from a normal law with standard deviations 2 and 0.6
along the directions at 30 and 120 degrees (seed 20260304), and one added point at (2, -12). The first principal
direction of the 50 points is at 32.8 degrees; with the outlier it turns to 55.6 degrees, by 22.8 degrees, and the
second variance grows from 0.28 to 2.31. The program checks these numbers."""

import math

import numpy as np

from _eym import angle_deg, pca
from mhb.figlib import WIDE, figure

RNG = np.random.default_rng(20260304)
TH = math.radians(30)
R = np.array([[math.cos(TH), -math.sin(TH)], [math.sin(TH), math.cos(TH)]])
Y = RNG.standard_normal((50, 2)) * [2.0, 0.6] @ R.T
OUT = np.array([2.0, -12.0])
M1, L1, V1, _, _ = pca(Y)
M2, L2, V2, _, _ = pca(np.vstack([Y, OUT]))


def deg(v):
    a = math.degrees(math.atan2(v[1], v[0]))
    return a if a > 0 else a + 180


assert round(deg(V1[:, 0]), 1) == 32.8 and round(deg(V2[:, 0]), 1) == 55.6
assert round(angle_deg(V1[:, 0], V2[:, 0]), 1) == 22.8
assert round(L1[1], 2) == 0.28 and round(L2[1], 2) == 2.31
assert Y.min() > -5 and Y.max() < 3

ALT = ("A scatter plot of 50 grey dots in a thin cloud along a line rising at about 30 degrees, and one accent dot "
       "far below at (2, -12). A solid line through the cloud at 33 degrees is the first direction without the "
       "outlier. A dashed line at 56 degrees, turned toward the outlier, is the first direction with it.")


@figure("c5-eym-outlier", size=(WIDE, 3.2), alt=ALT)
def outlier(c):
    c.axes(-6, 6, -13, 5, xlabel="x_1", ylabel="x_2", xticks=[-4, 4], yticks=[-12, -8, -4, 4], zero="", over=0.4)
    for y in Y:
        c.point(tuple(y), color="muted", r=1.2)
    c.point(tuple(OUT), color="accent", r=1.8, label=r"\text{outlier}", pos="right")
    for m, v, dash, t in ((M1, V1[:, 0], "solid", 4.5), (M2, V2[:, 0], "dashed", 5.5)):
        c.segment(tuple(m - t * v), tuple(m + t * v), color="accent", dash=dash, width=0.9)
    c.text(tuple(M1 + 4.5 * V1[:, 0]), "without", pos="right", size="footnotesize")
    c.text(tuple(M2 + 5.5 * V2[:, 0]), "with", pos="above", size="footnotesize")
