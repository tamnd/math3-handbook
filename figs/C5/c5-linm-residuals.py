"""C5, Chapter 2, fig:linm-residuals. The residuals of the least squares line of fuel economy on horsepower against
its fitted values, for the 392 cars. The accent curve is the difference between the quadratic fit and the line, as
a function of the fitted value: the curve that the residuals follow. The program checks the fitted range 3.63 to
32.68, the residual range -13.57 to 16.92, the low point -2.35 of the curve near the fitted value 20.2, and that 74
percent of the residuals with a fitted value above 28 are positive."""

import numpy as np

from _linm import cars, design, fit
from mhb.figlib import WIDE, figure

MPG, W, HP, ORG, NAME = cars()
B1, R1 = fit(design(HP), MPG)
B2, _ = fit(design(HP, HP ** 2), MPG)
F = design(HP) @ B1
assert (round(F.min(), 2), round(F.max(), 2), round(R1.min(), 2), round(R1.max(), 2)) == (3.63, 32.68, -13.57, 16.92)
H = np.linspace(46, 230, 1841)
FH = B1[0] + B1[1] * H
CH = B2[0] + B2[1] * H + B2[2] * H * H - FH
K = int(np.argmin(CH))
assert (round(CH[K], 2), round(FH[K], 1)) == (-2.35, 20.2)
assert round(np.mean(R1[F > 28] > 0), 2) == 0.74
assert round(CH[0], 1) == 5.4 and round(CH[-1], 1) == 11.1

ALT = ("A scatter plot of residuals from -13.6 to 16.9 up against fitted values from 3.6 to 32.7 miles per gallon "
       "across, with a horizontal line at 0. The grey points do not spread evenly about the line: they sit mostly "
       "above it at both ends and below it in the middle. An accent curve shaped like a U follows them, from 11.1 "
       "at the left end down to -2.35 near the fitted value 20.2 and up to 5.4 at the right end.")


@figure("c5-linm-residuals", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def residuals(c):
    c.axes(0, 35, -15, 18, xlabel=r"\hat y_i", ylabel=r"r_i",
           xticks=[10, 20, 30], yticks=[-10, 0, 10], origin=(0, -15), zero="", over=1.2)
    c.segment((0, 0), (35, 0), color="muted", width=0.5)
    for f, r in zip(F, R1):
        c.point((f, r), color="muted", r=0.9)
    c.curve([(f, r) for f, r in zip(FH, CH) if r < 17.5], color="accent")
