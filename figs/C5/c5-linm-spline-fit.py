"""C5, Chapter 2, fig:linm-spline-fit. The cubic regression spline of fuel economy on horsepower with the interior
knots 75, 93 and 125: least squares on the seven B-splines of fig:linm-spline-basis. The dashed line is the least
squares line. The program checks the residual sums of squares 7096.90 of the spline and 9385.92 of the line, the
R^2 values 0.702 and 0.606, and the shape of the spline: a top of 35.2 mpg near 55 hp, 21.8 mpg at 100 hp, a
bottom of 12.3 mpg near 198 hp and 14.4 mpg at 230 hp. It also checks that the line crosses the spline near 46, 80
and 165 hp, so that it lies above the spline from 80 to 165 hp and below it from 47 to 80 and from 165 to 230 hp."""

import numpy as np

from _linm import bsplines, cars, design, fit, knots, r2
from mhb.figlib import WIDE, figure

MPG, W, HP, ORG, NAME = cars()
INNER = [75.0, 93.0, 125.0]
T = knots(46.0, 230.0, INNER)
COEF, RES = fit(bsplines(T, 3, HP), MPG)
LINE, RL = fit(design(HP), MPG)
assert round(RES @ RES, 2) == 7096.90 and round(RL @ RL, 2) == 9385.92
assert round(r2(RES, MPG), 3) == 0.702 and round(r2(RL, MPG), 3) == 0.606
X = np.linspace(46, 230, 400)
S = bsplines(T, 3, X) @ COEF
XF = np.linspace(46, 230, 1841)
SF = bsplines(T, 3, XF) @ COEF
TOP, BOTTOM = int(np.argmax(SF)), int(np.argmin(SF))
assert (round(SF[TOP], 1), round(XF[TOP]), round(SF[BOTTOM], 1), round(XF[BOTTOM])) == (35.2, 55, 12.3, 198)
assert (round(float((bsplines(T, 3, [100.0]) @ COEF)[0]), 1), round(SF[-1], 1)) == (21.8, 14.4)
GAP = LINE[0] + LINE[1] * XF - SF
CROSS = np.where(np.diff(np.sign(GAP)) != 0)[0]
assert [round(XF[i]) for i in CROSS] == [46, 80, 165] and GAP[0] > 0 and GAP[-1] < 0
assert GAP[XF == 47.0][0] < 0 and GAP[XF == 120.0][0] > 0

ALT = ("A scatter plot of 392 cars with horsepower from 46 to 230 across and miles per gallon from 9 to 46.6 up. "
       "Dashed vertical lines mark the knots 75, 93 and 125. The accent spline curve has a top of 35.2 miles "
       "per gallon near 55 horsepower, falls fast to 21.8 at 100 and then more slowly to a bottom of 12.3 near "
       "198, and ends at 14.4 at 230. A dashed straight line lies above the curve from 80 to 165 horsepower and "
       "below it from 47 to 80 and from 165 to 230.")


@figure("c5-linm-spline-fit", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def spline_fit(c):
    c.axes(40, 240, 0, 50, xlabel=r"\text{horsepower}", ylabel=r"\text{mpg}",
           xticks=[50, 100, 150, 200], yticks=[10, 20, 30, 40], origin=(40, 0), zero="", over=8)
    for k in INNER:
        c.segment((k, 0), (k, 48), color="muted", width=0.4, dash="dashed")
        c.label((k, 48), f"{k:g}", pos="above", color="muted", size="scriptsize")
    for h, y in zip(HP, MPG):
        c.point((h, y), color="muted", r=0.9)
    c.segment((46, LINE[0] + 46 * LINE[1]), (230, LINE[0] + 230 * LINE[1]), color="ink", width=0.6,
              dash="dashed")
    c.curve(list(zip(X, S)), color="accent")
