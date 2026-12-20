"""C5, Chapter 3, fig:eym-gauge. The unit balls {x : Phi(x) <= 1} in the plane of three symmetric gauge functions:
the 1-norm (the nuclear norm of diag(x)), the 2-norm (the Frobenius norm) and the max norm (the 2-norm of a matrix).
Each ball is symmetric in the axes and in the diagonals. The point y = (0.8, 0.6) on the unit circle and the box
|x_i| <= |y_i| show the monotonicity: the box lies in the closed disc. The program checks the three gauge values of
y and of the corners of the box."""

import itertools
import math

import numpy as np

from mhb.figlib import HALF, figure

Y = np.array([0.8, 0.6])
GAUGES = {"1": lambda x: np.abs(x).sum(), "2": lambda x: math.hypot(*x), "inf": lambda x: np.abs(x).max()}
assert abs(GAUGES["2"](Y) - 1) < 1e-12 and abs(GAUGES["1"](Y) - 1.4) < 1e-12 and GAUGES["inf"](Y) == 0.8
for s in itertools.product((1, -1), repeat=2):
    for g in GAUGES.values():
        assert g(np.array(s) * Y) == g(Y) and g(Y[::-1]) == g(Y)

ALT = ("Three closed curves around the origin of the plane. The square with corners at plus and minus 1 is the ball "
       "of the max norm. The circle of radius 1 inside it is the ball of the 2-norm. The diamond with corners on the "
       "axes at distance 1 is the ball of the 1-norm. A shaded box from minus y to y, with y = (0.8, 0.6) on the "
       "circle, lies inside the circle and touches it at its four corners.")


@figure("c5-eym-gauge", size=(HALF, 2.6), alt=ALT)
def gauge(c):
    c.axes(-1.25, 1.25, -1.25, 1.25, xlabel="x_1", ylabel="x_2", xticks=[-1, 1], yticks=[-1, 1], zero="", over=0.2)
    c.region([(-Y[0], -Y[1]), (Y[0], -Y[1]), (Y[0], Y[1]), (-Y[0], Y[1])], color="series4")
    c.polygon([(1, 1), (-1, 1), (-1, -1), (1, -1)], color="series3", width=0.9)
    c.circle((0, 0), 1, color="series2", width=0.9)
    c.polygon([(1, 0), (0, 1), (-1, 0), (0, -1)], color="series1", width=0.9)
    c.point(tuple(Y), color="ink", label="y", pos="above right")
    c.label((0.98, 1.0), r"\Phi_\infty", pos="above right", color="series3", size="footnotesize")
    c.label((-0.74, 0.74), r"\Phi_2", pos="above left", color="series2", size="footnotesize")
    c.label((0.18, 0.82), r"\Phi_1", pos="right", color="series1", size="footnotesize")
