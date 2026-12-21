"""C5, Chapter 6, fig:msel-fits. The polynomial fits of degree 1, 3 and 12 of mpg on horsepower, fitted to the 50
training cars (seed 7, dark points); the 342 test cars are grey. The curve of degree 12 leaves the frame between 180
and 200 horsepower. The program checks the values the text quotes: degree 12 gives 433 at 195 horsepower, 10.0 at
200 and -357781 at 230, while degree 1 and degree 3 give 6.8 and 11.3 at 200; no training car has more than 200
horsepower, and 10 test cars have more."""

import numpy as np

from _msel import Cars, pieces
from mhb.figlib import WIDE, figure
from _linm import powers, to_unit

C = Cars()
DEG = [1, 3, 12]
COEF = {d: C.errors(d)[2] for d in DEG}


def curve(d, h):
    return powers(to_unit(np.asarray(h, dtype=float), 46, 230), d) @ COEF[d]


GRID = np.linspace(46, 230, 737)
H200 = [round(float(curve(d, [200.0])[0]), 1) for d in DEG]
assert H200 == [6.8, 11.3, 10.0], H200
assert round(float(curve(12, [195.0])[0])) == 433 and curve(12, GRID[GRID <= 180]).max() < 50
assert round(float(curve(12, [230.0])[0])) == -357781
assert C.hp[C.train].max() == 200 and C.hp[C.train].min() == 46 and int((C.hp[C.test] > 200).sum()) == 10

ALT = ("A scatter plot of mpg against horsepower, 46 to 230. Fifty dark training points and 342 grey test points. "
       "The line of degree 1 falls steadily and misses the bend. The cubic follows the bend. The curve of degree 12 "
       "bends to pass near the training points. Between 180 and 200 horsepower, where there are few training cars, it "
       "shoots up out of the frame to 433 mpg, comes back at 200, and then plunges below zero.")


@figure("c5-msel-fits", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def fits(c):
    c.axes(40, 240, 0, 50, xlabel=r"\text{horsepower}", ylabel=r"\text{mpg}", xticks=[50, 100, 150, 200],
           yticks=[10, 20, 30, 40, 50], origin=(40, 0), zero="", over=8)
    for i in C.test:
        c.point((C.hp[i], C.y[i]), color="muted", r=0.8)
    for i in C.train:
        c.point((C.hp[i], C.y[i]), color="ink", r=1.2)
    for k, d in enumerate(DEG):
        for p in pieces(GRID, curve(d, GRID), 0, 50):
            c.curve(p, color=f"series{k + 1}", width=1.0)
    for k, d in enumerate(DEG):
        c.text((204, 48 - 4 * k), f"degree {d}", pos="right", color=f"series{k + 1}", size="footnotesize")
