"""A1, Chapter 14, fig:pca-fails. Three clouds where PCA misleads.

In each panel the arrows are 2 sqrt(lambda_1) w_1 and 2 sqrt(lambda_2) w_2 from the mean. (a) The twelve points
(cos 30k, sin 30k): S = 6/11 I, so the directions are any orthonormal pair; the circle of radius 2 sqrt(6/11) is the
ellipse of two standard deviations. (b) The nineteen points (cos t, sin t) for t = -45, -30, ..., 225 degrees: the
first direction keeps 64% of the variance, and the best line through the mean misses the arc. (c) The five points of
ex:pca-five-points and the point (10, 0): the first direction turns from 45 degrees to -31.5 degrees. The method:
c14kit.pca computes S, the eigenvalues and the directions, and the program checks the numbers of the caption.
"""

import math

import numpy as np
from c14kit import FIVE, ellipse, pca

from mhb.figlib import FULL, figure, style

T12 = np.radians(np.arange(0, 360, 30))
CIRCLE = np.c_[np.cos(T12), np.sin(T12)]
MA, SA, LA, _, _ = pca(CIRCLE)
assert np.allclose(SA, 6 / 11 * np.eye(2)) and np.allclose(MA, 0)
T19 = np.radians(np.arange(-45, 226, 15))
ARC = np.c_[np.cos(T19), np.sin(T19)]
MB, SB, LB, WB, _ = pca(ARC)
assert len(ARC) == 19 and round(100 * LB[0] / LB.sum()) == 64
SIX = np.vstack([FIVE, [10.0, 0.0]])
_, _, _, W5, _ = pca(FIVE)
MC, SC, LC, WC, _ = pca(SIX)
assert np.isclose(math.degrees(math.atan2(W5[1, 0], W5[0, 0])), 45)
ANG = math.degrees(math.atan2(WC[1, 0], WC[0, 0]))
assert round(ANG, 1) == -31.5 and round(45 - ANG, 1) == 76.5
ALT = ("Three panels. Left: twelve points evenly spaced on a circle, a circle around them and two perpendicular "
       "arrows of equal length. Middle: nineteen points on three quarters of a circle, open at the bottom, with a "
       "long horizontal arrow and a shorter vertical arrow from the mean, which lies inside the arc. Right: the "
       "five points that rise to the right and one far point at (10, 0); the long arrow now points down to the "
       "right.")


def arrows(c, m, lam, w):
    c.arrow(m, m + 2 * math.sqrt(lam[0]) * w[:, 0], color="accent", width=style.CURVE)
    c.arrow(m, m + 2 * math.sqrt(lam[1]) * w[:, 1], color="ink", width=style.CURVE)


@figure("a1-pca-fails", size=(FULL, 2.0), panels=3, share=False, alt=ALT)
def fails(a, b, c):
    a.view(-1.7, 1.7, -1.7, 1.7)
    a.circle((0, 0), 2 * math.sqrt(6 / 11), color="muted", width=style.CTRL)
    for p in CIRCLE:
        a.point(p, color="ink", r=1.4)
    arrows(a, MA, LA, np.eye(2))
    a.caption = "no preferred direction"
    b.view(-1.8, 1.8, -1.2, 1.6)
    b.curve(ellipse(MB, SB, 2.0), color="muted", width=style.CTRL)
    for p in ARC:
        b.point(p, color="ink", r=1.4)
    arrows(b, MB, LB, WB)
    b.caption = "a curve"
    c.view(-2.0, 12.0, -2.6, 10.6)
    c.curve(ellipse(MC, SC, 2.0), color="muted", width=style.CTRL)
    for p in SIX:
        c.point(p, color="ink", r=1.4)
    arrows(c, MC, LC, WC)
    c.caption = "an outlier"
