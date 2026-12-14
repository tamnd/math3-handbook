"""A1, Chapter 11, fig:residuals-squares. The squares of the residuals, drawn as squares, for the best line and for
another line.

The method: the points are (0, 1), (1, 2), (2, 2), (3, 4). On the left is the regression line y = 0.9 + 0.9 t, found
from the normal equations; on the right is the line y = 1 + 0.8 t. For each point the program draws a square whose
side is the vertical residual, so that its area is the squared residual. It checks that the areas add up to 0.70 on
the left and to 0.76 on the right, and that no line c + d t on a grid round the best one has a smaller sum.
"""

import numpy as np

from mhb.figlib import FULL, figure

T = np.array([0.0, 1, 2, 3])
Y = np.array([1.0, 2, 2, 4])
A = np.column_stack([np.ones(4), T])
BEST = np.linalg.solve(A.T @ A, A.T @ Y)
OTHER = np.array([1.0, 0.8])


def sse(cd):
    r = Y - A @ cd
    return float(r @ r)


assert np.allclose(BEST, (0.9, 0.9)) and abs(sse(BEST) - 0.70) < 1e-12 and abs(sse(OTHER) - 0.76) < 1e-12
for dc in np.linspace(-0.5, 0.5, 11):
    for dd in np.linspace(-0.5, 0.5, 11):
        assert sse(BEST + (dc, dd)) >= sse(BEST) - 1e-12
ALT = ("Two copies of the four points with a line through each copy. Each point carries a shaded square whose side "
       "is its vertical distance to the line. On the left, for the best line, the squares have total area 0.70. On the "
       "right, for the line y = 1 + 0.8 t, they have total area 0.76.")


def panel(c, cd, words):
    c.axes(0, 3.6, 0, 4.4, xlabel="t", ylabel="y", xticks=[1, 2, 3], yticks=[1, 2, 3, 4])
    cc, dd = cd
    c.function(lambda t: cc + dd * t, -0.2, 3.6)
    for t, y in zip(T, Y, strict=True):
        r = y - (cc + dd * t)
        if abs(r) > 1e-12:          # the square on the residual, on the right of the vertical segment
            c.region([(t, y), (t + abs(r), y), (t + abs(r), y - r), (t, y - r)], color="accent", k=0.75,
                     edge="accent")
        c.point((t, y))
    c.text((1.7, -0.75), words, size="footnotesize")


@figure("a1-residuals-squares", size=(FULL, 2.4), panels=2, alt=ALT)
def squares(a, b):
    panel(a, BEST, r"$y = 0.9 + 0.9t$: area $0.70$")
    panel(b, OTHER, r"$y = 1 + 0.8t$: area $0.76$")
