"""C5, Chapter 2, fig:linm-opening. The 392 cars of Auto MPG that have a horsepower, with fuel economy in miles per
gallon against weight in thousands of pounds, and the least squares line. The program checks the line
46.22 - 7.647 w, its residual sum of squares 7321.23 and R^2 = 0.693."""

import numpy as np

from _linm import cars, design, fit, r2
from mhb.figlib import WIDE, figure

MPG, W, HP, ORG, NAME = cars()
WK = W / 1000
B, RES = fit(design(WK), MPG)
assert (round(B[0], 2), round(B[1], 3)) == (46.22, -7.647)
assert round(RES @ RES, 2) == 7321.23 and round(r2(RES, MPG), 3) == 0.693
assert (WK.min(), WK.max(), MPG.min(), MPG.max()) == (1.613, 5.14, 9.0, 46.6)
assert (round(B[0] + 1.6 * B[1], 1), round(B[0] + 5.1 * B[1], 1)) == (34.0, 7.2)

ALT = ("A scatter plot of 392 cars with weight from 1600 to 5100 pounds across and fuel economy from 9 to 46.6 miles "
       "per gallon up. The grey points fall from upper left to lower right in a band that bends a little, flatter "
       "for heavy cars. The accent least squares line falls from about 34.0 miles per gallon at 1600 pounds to "
       "about 7.2 at 5100 pounds.")


@figure("c5-linm-opening", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def opening(c):
    c.axes(1.4, 5.4, 5, 50, xlabel=r"\text{weight (1000 lb)}", ylabel=r"\text{mpg}",
           xticks=[2, 3, 4, 5], yticks=[10, 20, 30, 40], origin=(1.4, 5), zero="", over=0.15)
    for w, y in zip(WK, MPG):
        c.point((w, y), color="muted", r=0.9)
    c.curve([(1.5, B[0] + B[1] * 1.5), (5.25, B[0] + B[1] * 5.25)], color="accent")
    c.label((4.0, B[0] + B[1] * 4.0), r"\hat y = 46.22 - 7.647\,w", pos="above right", color="accent",
            size="footnotesize")
