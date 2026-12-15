"""A1, Chapter 14, fig:best-line. The best line of PCA and the regression line of the five points.

(a) The five points (1, 2), (3, 4), (4, 5), (5, 8), (7, 6) and the line y = x + 1 through the mean (4, 5) along
w_1 = (1, 1)/sqrt 2, with the perpendicular segments to it. The sum of their squared lengths is 4 = (N - 1) lambda_2.
(b) The regression line y = 0.8 x + 1.8 of y on x with the vertical gaps, whose squares add up to 7.2; the dashed
line is the regression line of x on y, y = 5 + 1.25 (x - 4); the thin coloured line is the line of PCA again. The method: the
program computes the feet and the gaps and checks both sums and the slopes s12/s1^2 and s2^2/s12.
"""

import numpy as np
from c14kit import FIVE, pca

from mhb.figlib import FULL, figure, style

M, S, LAM, W, Z = pca(FIVE)
w1 = W[:, 0]
FEET = [M + ((p - M) @ w1) * w1 for p in FIVE]
assert np.isclose(sum(np.sum((p - f) ** 2) for p, f in zip(FIVE, FEET)), 4.0)
b = S[0, 1] / S[0, 0]
a0 = M[1] - b * M[0]
assert np.isclose(b, 0.8) and np.isclose(a0, 1.8)
GAPS = FIVE[:, 1] - (a0 + b * FIVE[:, 0])
assert np.isclose(np.sum(GAPS ** 2), 7.2)
bx = S[1, 1] / S[0, 1]
assert np.isclose(bx, 1.25)
assert b < w1[1] / w1[0] < bx
ALT = ("Two panels with the same five points. Left: the line y = x + 1 and short perpendicular segments from the "
       "points to it. Right: a flatter line y = 0.8x + 1.8 with vertical segments from the points to it, a steeper "
       "dashed line, and a thin line between them; all three lines cross at the point (4, 5).")


def frame(c):
    c.view(-0.2, 9.0, -0.2, 9.5)
    c.axes(0, 8.4, 0, 9.0, xticks=[2, 4, 6, 8], yticks=[2, 4, 6, 8], over=0.3)


@figure("a1-best-line", size=(FULL, 2.6), panels=2, alt=ALT)
def best_line(pa, pb):
    frame(pa)
    pa.line((0, 1), (8, 9), color="accent", width=style.CURVE)
    for p, f in zip(FIVE, FEET):
        if np.linalg.norm(p - f) > 1e-9:
            pa.segment(p, f, color="accent", width=style.CTRL)
            pa.right_angle(f, p, (8, 9), s=3.5)
    for p in FIVE:
        pa.point(p, color="ink", r=1.5)
    pa.point(M, color="ink", hollow=True, r=2.2)
    pa.label((6.6, 3.4), r"y = x + 1", pos="center", color="accent", size="footnotesize")
    pa.caption = r"PCA: $\sum d_i^2 = 4$"
    frame(pb)
    pb.line((0, 1), (8, 9), color="accent", width=style.CTRL)
    pb.line((0, a0), (8.4, a0 + b * 8.4), color="ink", width=style.CURVE)
    pb.line((0.4, 5 + bx * (0.4 - 4)), (7.6, 5 + bx * (7.6 - 4)), color="muted", width=style.VECTOR,
            dash="dashed")
    for p, g in zip(FIVE, GAPS):
        if abs(g) > 1e-9:
            pb.segment(p, (p[0], p[1] - g), color="ink", width=style.CTRL)
    for p in FIVE:
        pb.point(p, color="ink", r=1.5)
    pb.point(M, color="ink", hollow=True, r=2.2)
    pb.label((6.6, 3.4), r"y = 0.8x + 1.8", pos="center", color="ink", size="footnotesize")
    pb.caption = r"regression: $\sum g_i^2 = 7.2$"
