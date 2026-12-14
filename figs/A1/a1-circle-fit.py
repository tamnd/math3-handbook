"""A1, Chapter 11, fig:circle-fit. A circle fitted to five points by the linear trick.

The method: the points are (1, 0), (0, 1), (-1, 0), (0, -1) and (1, 1). The circle (x - a)^2 + (y - b)^2 = r^2 is the
linear equation 2a x + 2b y + c = x^2 + y^2 in the unknowns a, b and c = r^2 - a^2 - b^2. The program solves the
normal equations of the five equations, checks the exact answer a = b = 1/9, c = 10/9 of the text, and draws the
circle with the center (1/9, 1/9) and the radius sqrt(92)/9. It also checks that no circle on a grid of centers and
radii round the fitted one has a smaller sum of squared residuals of the linear equations.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

PTS = np.array([(1.0, 0), (0, 1), (-1, 0), (0, -1), (1, 1)])
A = np.column_stack([2 * PTS[:, 0], 2 * PTS[:, 1], np.ones(5)])
B = (PTS ** 2).sum(axis=1)
X = np.linalg.solve(A.T @ A, A.T @ B)
assert np.allclose(X, (1 / 9, 1 / 9, 10 / 9))
CX, CY, CC = X
RAD = math.sqrt(CC + CX ** 2 + CY ** 2)
assert abs(RAD - math.sqrt(92) / 9) < 1e-12


def sse(v):
    r = B - A @ v
    return float(r @ r)


for da in np.linspace(-0.2, 0.2, 5):
    for db in np.linspace(-0.2, 0.2, 5):
        for dc in np.linspace(-0.2, 0.2, 5):
            assert sse(X + (da, db, dc)) >= sse(X) - 1e-12
ALT = ("Five dots: four on the unit circle at the ends of the axes and one at (1, 1), outside it. A circle drawn in "
       "the accent colour passes near all five; its center, marked by a small cross, lies a little up and to the "
       "right of the origin, and its radius is about 1.07.")


@figure("a1-circle-fit", size=(WIDE, 2.5), alt=ALT)
def circle_fit(c):
    c.axes(-1.5, 1.6, -1.5, 1.6, xlabel="x", ylabel="y", xticks=(), yticks=())
    c.circle((0, 0), 1.0, color="muted", width=0.5, dash="dashed")
    c.circle((CX, CY), RAD, color="accent", width=1.2)
    for p in PTS:
        c.point(p)
    c.segment((CX - 0.06, CY - 0.06), (CX + 0.06, CY + 0.06), color="accent", width=0.8)
    c.segment((CX - 0.06, CY + 0.06), (CX + 0.06, CY - 0.06), color="accent", width=0.8)
    c.label((1, 1), r"(1, 1)", pos="above right", size="footnotesize")
