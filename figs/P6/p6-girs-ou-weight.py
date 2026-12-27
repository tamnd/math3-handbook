"""P6, Chapter 7, fig:girs-ou-weight. The two laws of B_1 in the proof of prop:girs-quadratic-functional.

(a) The standard normal density (dashed), the law of B_1 under P, and the normal density with the variance
v = (1 - e^{-2})/2 = 0.4323 (solid), the law of B_1 under Q, where B is an Ornstein-Uhlenbeck process. (b) The factor
e^{(y^2 - 1)/2} of the proof for |y| <= 2.5, with the level 1 (dashed). The program checks v and that the mean of the
factor under N(0, v) is (cosh 1)^{-1/2} = 0.8050 by the trapezoid rule.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _girs import curve

V = (1 - math.exp(-2)) / 2


def normal(y, v):
    return math.exp(-y * y / (2 * v)) / math.sqrt(2 * math.pi * v)


def factor(y):
    return math.exp((y * y - 1) / 2)


GRID = np.linspace(-12, 12, 24001)
VALUES = np.array([factor(y) * normal(y, V) for y in GRID])
MEAN = float(((VALUES[:-1] + VALUES[1:]) / 2).sum() * (GRID[1] - GRID[0]))
assert abs(V - 0.4323) < 5e-5 and abs(MEAN - math.cosh(1) ** -0.5) < 1e-6 and abs(MEAN - 0.8050) < 5e-5

ALT = ("Two panels. The first one shows two bell-shaped curves centred at 0 over the interval from -3.5 to 3.5: a "
       "dashed one with the peak about 0.4, and a solid narrower one with the peak about 0.6. The second one shows a "
       "U-shaped curve that is lowest, at about 0.61, at 0, crosses a dashed horizontal line at the height 1 at -1 and "
       "1, and rises steeply to about 14 at -2.5 and 2.5.")


@figure("p6-girs-ou-weight", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def ou_weight(a, b):
    a.axes(-3.5, 3.5, 0, 0.66, xlabel="y", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0.2, 0.4, 0.6],
           over=0.05, origin=(-3.5, 0), zero="")
    a.curve(curve(lambda y: normal(y, 1), -3.5, 3.5, 300), color="ink", width=0.8, dash="dashed")
    a.curve(curve(lambda y: normal(y, V), -3.5, 3.5, 300), color="series1", width=1.0)
    b.axes(-2.5, 2.5, 0, 14.5, xlabel="y", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[1, 5, 10], over=0.5,
           origin=(-2.5, 0), zero="")
    b.path([(-2.5, 1), (2.5, 1)], color="ink", width=0.5, dash="dashed")
    b.curve(curve(factor, -2.5, 2.5, 300), color="series1", width=1.0)
