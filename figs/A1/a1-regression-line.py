"""A1, Chapter 11, fig:regression-line. Four points, their regression line, and the vertical residuals.

The method: the points are (0, 1), (1, 2), (2, 2), (3, 4). The program solves the normal equations for the line
y = c + d t, finds c = d = 0.9, and checks the facts of prop:regression-line: the residuals 0.1, 0.2, -0.7, 0.4 add up
to 0, the line passes through the mean point (1.5, 2.25), and the sum of the squared residuals is 0.7.
"""

import numpy as np

from mhb.figlib import WIDE, figure

T = np.array([0.0, 1, 2, 3])
Y = np.array([1.0, 2, 2, 4])
A = np.column_stack([np.ones(4), T])
C, D = np.linalg.solve(A.T @ A, A.T @ Y)
RES = Y - (C + D * T)
assert np.allclose((C, D), (0.9, 0.9)) and np.allclose(RES, (0.1, 0.2, -0.7, 0.4))
assert abs(RES.sum()) < 1e-12 and abs(C + D * T.mean() - Y.mean()) < 1e-12
assert abs(RES @ RES - 0.7) < 1e-12
ALT = ("Four points in the plane at t = 0, 1, 2 and 3 with heights 1, 2, 2 and 4, and the line y = 0.9 + 0.9 t. A "
       "short vertical segment joins each point to the line; the segments are labelled with the residuals 0.1, 0.2, "
       "-0.7 and 0.4. A hollow dot on the line marks the mean point (1.5, 2.25).")


@figure("a1-regression-line", size=(WIDE, 2.5), alt=ALT)
def regression(c):
    c.axes(0, 3.6, 0, 4.4, xlabel="t", ylabel="y", xticks=[1, 2, 3], yticks=[1, 2, 3, 4], grid=True)
    c.function(lambda t: C + D * t, -0.2, 3.6)
    c.label((3.6, C + D * 3.6), r"y = 0.9 + 0.9t", pos="right", color="accent", size="footnotesize")
    for t, y, r in zip(T, Y, RES, strict=True):
        c.segment((t, y), (t, y - r), color="ink", width=1.0)
        c.point((t, y))
        word = f"{r:+.1f}".replace("+", "")
        if t == 0:    # the gap is too short to hold the label: set it under the line, at the foot
            c.label((t, y - r), word, pos="below right", size="scriptsize")
        else:
            c.label((t, y - r / 2), word, pos="left" if t in (1, 3) else "right", size="scriptsize")
    c.point((T.mean(), Y.mean()), color="accent", hollow=True, r=2.2)
    c.label((T.mean(), Y.mean()), r"(\bar t, \bar y)", pos="above left", color="accent", size="footnotesize")
