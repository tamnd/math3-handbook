"""A2, Chapter 3, fig:dual-functional-sum. Functionals add by adding their values, which tilts the level lines.

phi(x, y) = x and psi(x, y) = y have vertical and horizontal level lines. Their sum phi + psi = x + y has the level
lines x + y = k, which pass through the crossings of the line phi = i with the line psi = k - i. The program checks
that each such crossing (i, k - i) lies on the line phi + psi = k.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

R = 2.4
KS = range(-2, 3)
for k in range(-4, 5):
    for i in KS:
        p = np.array([i, k - i])
        assert p[0] + p[1] == k


def diag(k):
    xs = np.linspace(-R, R, 400)
    ys = k - xs
    keep = np.abs(ys) <= R
    return np.column_stack([xs[keep], ys[keep]])


ALT = ("A square grid: the vertical lines are the level lines of phi = x and the horizontal lines those of psi = y. "
       "Diagonal lines of slope minus one, through the grid crossings, are the level lines of phi + psi. The diagonal "
       "phi + psi = 1 is labelled and passes through the crossings (0, 1), (1, 0) and (2, -1).")


@figure("a2-dual-functional-sum", size=(WIDE, 2.4), alt=ALT)
def fsum(c):
    c.axes(-R, R, -R, R, xlabel="x", ylabel="y", xticks=(), yticks=())
    for k in KS:
        c.segment((k, -R), (k, R), color="series1", width=style.CTRL)
        c.segment((-R, k), (R, k), color="series2", width=style.CTRL)
    for k in range(-3, 4):
        pts = diag(k)
        c.path(pts, color="ink" if k == 1 else "muted", width=style.VECTOR if k == 1 else style.CTRL)
    c.label(diag(1)[-1], r"\varphi + \psi = 1", pos="right", color="ink", size="footnotesize")
    for p in [(0, 1), (1, 0), (2, -1)]:
        c.point(p, color="ink", r=2.2)
    c.label((2, -R), r"\varphi = 2", pos="below", color="series1", size="footnotesize")
    c.label((-R, -2), r"\psi = -2", pos="left", color="series2", size="footnotesize")
