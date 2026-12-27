"""P6, Chapter 9, fig:ltim-convex. A convex function, its left derivative and its second derivative.

(a) The convex function f(x) = |x| + x^2/2 (solid) with the lines y = x and y = -x (dashed), the right and the left
tangent at 0; f lies above both. (b) The left derivative f'_-(x) = sgn(x) + x with sgn(0) = -1: the value at 0 is -1
(filled dot) and the limit from the right is 1 (hollow dot). The jump of height 2 is the mass 2 of mu = f'' at 0; away
from 0 the slope 1 is the density of mu.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _ltim import curve


def f(x):
    return abs(x) + x * x / 2


def left_derivative(x):
    return np.where(x > 0, 1.0, -1.0) + x


assert abs(f(1.5) - 2.625) < 1e-12 and abs(f(-1.5) - 2.625) < 1e-12
assert all(f(x) >= abs(x) for x in np.linspace(-1.5, 1.5, 301))
assert abs(left_derivative(np.array([0.0]))[0] + 1) < 1e-12 and abs(left_derivative(np.array([1e-9]))[0] - 1) < 1e-6

ALT = ("Two panels. The first one shows a convex curve over [-1.5, 1.5], symmetric about 0, with a corner at the "
       "point (0, 0) and the value 2.6 at both ends; two dashed straight lines of slope 1 and -1 pass through the "
       "corner below the curve. The second one shows two straight pieces of slope 1: on the left, the piece from "
       "(-1.5, -2.5) up to a filled dot at (0, -1); on the right, the piece from a hollow dot at (0, 1) up to "
       "(1.5, 2.5). A vertical double arrow labelled 2 joins the two dots.")


@figure("p6-ltim-convex", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def convex(a, b):
    a.axes(-1.5, 1.5, -0.3, 2.8, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[1, 2], over=0.06,
           origin=(-1.5, -0.3), zero="")
    a.path([(-1.5, 0), (1.5, 0)], color="muted", width=0.3)
    a.curve([(-1.5, 1.5), (0.3, -0.3)], color="series2", width=0.6, dash="dashed")
    a.curve([(-0.3, -0.3), (1.5, 1.5)], color="series2", width=0.6, dash="dashed")
    a.curve(curve(f, -1.5, 1.5, 300), color="series1", width=0.8)
    a.label((1.2, f(1.2)), "f", pos="left")
    b.axes(-1.5, 1.5, -2.6, 2.6, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[-2, -1, 1, 2], over=0.06,
           origin=(-1.5, -2.6), zero="")
    b.path([(-1.5, 0), (1.5, 0)], color="muted", width=0.3)
    b.curve([(-1.5, -2.5), (0, -1)], color="series1", width=0.8)
    b.curve([(0, 1), (1.5, 2.5)], color="series1", width=0.8)
    b.point((0, -1), color="series1")
    b.point((0, 1), color="series1", hollow=True)
    b.arrow((0.25, -0.95), (0.25, 0.95), color="series2", both=True, label="2", at=0.5, pos="right")
    b.label((0.6, 2.2), "f'_-", pos="left")
