"""C5, Chapter 2, fig:linm-polynomial. Polynomial fits of degree 1, 2, 5 and 10 of fuel economy on horsepower for
the 392 cars, computed on horsepower mapped onto [-1, 1]. The program checks the residual sums of squares 9385.92,
7442.03, 7223.37 and 7059.73; that the curves of degree 2, 5 and 10 stay within 1.5 mpg of each other from 80 to
180 hp; and their values 38.1, 35.0 and 32.7 at 46 hp and 14.8, 16.4 and 14.8 at 230 hp."""

import numpy as np

from _linm import cars, fit, powers, to_unit
from mhb.figlib import WIDE, figure

MPG, W, HP, ORG, NAME = cars()
LO, HI = HP.min(), HP.max()
DEG = [1, 2, 5, 10]
COEF = {}
for d in DEG:
    b, res = fit(powers(to_unit(HP), d), MPG)
    COEF[d] = b
    assert round(res @ res, 2) == {1: 9385.92, 2: 7442.03, 5: 7223.37, 10: 7059.73}[d]
GRID = np.linspace(LO, HI, 300)


def curve(d, x):
    return powers(to_unit(x, LO, HI), d) @ COEF[d]


MID = np.linspace(80, 180, 201)
assert max(np.abs(curve(a, MID) - curve(b, MID)).max() for a in DEG[1:] for b in DEG[1:]) < 1.5
assert [round(float(curve(d, np.array([46.0]))[0]), 1) for d in DEG[1:]] == [38.1, 35.0, 32.7]
assert [round(float(curve(d, np.array([230.0]))[0]), 1) for d in DEG[1:]] == [14.8, 16.4, 14.8]
assert (LO, HI) == (46, 230)
assert all(0 < v < 48 for d in DEG for v in curve(d, GRID))

ALT = ("A scatter plot of 392 cars with horsepower from 46 to 230 across and miles per gallon from 9 to 46.6 up, "
       "with four fitted curves. The line of degree 1 misses the bend of the grey points: it lies below them at "
       "both ends and above them in the middle. The curves of degree 2, 5 and 10 follow the bend and stay within "
       "1.5 miles per gallon of each other from 80 to 180 horsepower. At the ends, where there are few cars, they "
       "part: at 46 horsepower they give 38.1, 35.0 and 32.7, and at 230 horsepower 14.8, 16.4 and 14.8.")


@figure("c5-linm-polynomial", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def polynomial(c):
    c.axes(40, 240, 0, 50, xlabel=r"\text{horsepower}", ylabel=r"\text{mpg}",
           xticks=[50, 100, 150, 200], yticks=[10, 20, 30, 40], origin=(40, 0), zero="", over=8)
    for h, y in zip(HP, MPG):
        c.point((h, y), color="muted", r=0.9)
    for k, d in enumerate(DEG):
        c.curve(list(zip(GRID, curve(d, GRID))), color=f"series{k + 1}", width=1.0)
    for k, d in enumerate(DEG):
        c.text((172, 46 - 3.6 * k), f"degree {d}", pos="right", color=f"series{k + 1}", size="footnotesize")
