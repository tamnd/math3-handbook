"""C1, Chapter 7, fig:dls-opening. The system 1e-20 x1 + x2 = 1, x1 + x2 = 2 solved by elimination without and
with partial pivoting. The program solves it with the Python copy of the Go function Factor and checks that the
two computed solutions are (0, 1) and (1, 1), as the Go example prints."""

from _dls import factor, solve
from mhb.figlib import WIDE, figure

A = [[1e-20, 1.0], [1.0, 1.0]]
b = [1.0, 2.0]
NOPIV = solve(factor(A, pivot=False), b)
PIV = solve(factor(A, pivot=True), b)
assert NOPIV == [0.0, 1.0] and PIV == [1.0, 1.0], (NOPIV, PIV)

ALT = ("Two lines in the plane with axes x1 and x2: a horizontal line at x2 = 1 and a falling line x1 + x2 = 2. "
       "They cross at (1, 1), where a filled dot marks the solution computed with pivoting. A hollow dot at (0, 1) on "
       "the horizontal line marks the solution computed without pivoting, one unit away from the crossing.")


@figure("c1-dls-opening", size=(WIDE * 0.8, 2.2), alt=ALT)
def opening(c):
    c.axes(-0.7, 2.4, -0.4, 2.3, xlabel="x_1", ylabel="x_2", xticks=[0, 1, 2], yticks=[0, 1, 2], origin=(-0.7, -0.4),
           zero="")
    c.curve([(-0.7, 1.0), (2.4, 1.0)], color="ink")
    c.curve([(-0.1, 2.1), (2.3, -0.3)], color="accent")
    c.label((2.4, 1.0), r"10^{-20} x_1 + x_2 = 1", pos="above left", size="footnotesize")
    c.label((0.1, 1.9), r"x_1 + x_2 = 2", pos="right", size="footnotesize", color="accent")
    c.point(tuple(NOPIV), hollow=True, r=2.2)
    c.point(tuple(PIV), r=2.2)
    c.label(tuple(NOPIV), "no pivoting", pos="above", math=False, size="scriptsize", gap=4)
    c.label(tuple(PIV), "pivoting", pos="below left", math=False, size="scriptsize", gap=4)
