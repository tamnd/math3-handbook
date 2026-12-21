"""C5, Chapter 2, fig:linm-robust. Simulated data, with the generator and seed of examples/C5/linmodel: 35 points
near the line y = 2 + 0.5 x and 5 outliers near y = 0 at x = 7.5, 8, 8.5, 9 and 9.5. The dashed line is least
squares and the accent line is the Huber fit with c = 1.345 s, where s = 1.4826 MAD of the least squares
residuals. The program checks the lines 2.43 + 0.283 x and 1.90 + 0.470 x, the scale 1.051, and that IRLS takes 7
steps with an objective that falls at each step from 51.62 to 42.98."""

import numpy as np

from _linm import design, fit, irls, mad_scale, simulated
from mhb.figlib import WIDE, figure

X, Y = simulated()
LS, RES = fit(design(X), Y)
S = mad_scale(RES)
HU, OBJ = irls(design(X), Y, 1.345 * S)
assert (round(LS[0], 2), round(LS[1], 3), round(HU[0], 2), round(HU[1], 3)) == (2.43, 0.283, 1.90, 0.470)
assert round(S, 3) == 1.051 and len(OBJ) - 1 == 7 and all(a >= b for a, b in zip(OBJ, OBJ[1:]))
assert (round(OBJ[0], 2), round(OBJ[-1], 2)) == (51.62, 42.98)
assert 0 < X.min() and X.max() < 10 and -1.2 < Y.min() and Y.max() < 7.4

ALT = ("A scatter plot of simulated data with x from 0 to 10 across and y from -1.2 to 7.3 up. Thirty-five grey "
       "points rise along a line from about 2 at x = 0 to about 7 at x = 10. Five hollow points sit near 0 at x "
       "from 7.5 to 9.5. A dashed least squares line, 2.43 + 0.283 x, is pulled down toward the hollow points and "
       "lies below most grey points on the right. The accent Huber line, 1.90 + 0.470 x, stays with the grey "
       "points.")


@figure("c5-linm-robust", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def robust(c):
    c.axes(0, 10.5, -2, 8, xlabel=r"x", ylabel=r"y", xticks=[2, 4, 6, 8, 10], yticks=[0, 2, 4, 6],
           origin=(0, -2), zero="", over=0.4)
    c.segment((0, 0), (10.5, 0), color="muted", width=0.5)
    for x, y in zip(X[:35], Y[:35]):
        c.point((x, y), color="muted", r=1.1)
    for x, y in zip(X[35:], Y[35:]):
        c.point((x, y), color="ink", r=1.5, hollow=True)
    c.segment((0, LS[0]), (10.3, LS[0] + 10.3 * LS[1]), color="ink", width=0.7, dash="dashed")
    c.curve([(0, HU[0]), (10.3, HU[0] + 10.3 * HU[1])], color="accent")
    c.label((4.4, HU[0] + 4.4 * HU[1]), r"\text{Huber}", pos="above left", color="accent", size="footnotesize")
    c.label((4.6, LS[0] + 4.6 * LS[1]), r"\text{least squares}", pos="below right", size="footnotesize")
