"""N2, Chapter 10, fig:mult-order-swap.

The triangle T = {(x, y) : 0 <= x <= y <= 1} read in two orders. (a) For fixed x in [0, 1], y runs from x to 1.
(b) For fixed y in [0, 1], x runs from 0 to y. The integral of e^(y^2) over T is (e - 1)/2 = 0.8591 in the order
(b); in the order (a) the inner integral has no elementary antiderivative.

The method: the program computes the integral over T with the midpoint rule on 1000 x 1000 squares, with the
indicator of T, and compares with (e - 1)/2.
"""

import math

import numpy as np

from mhb.figlib import figure

m = (np.arange(1000) + 0.5) / 1000
X, Y = np.meshgrid(m, m)
VAL = (np.exp(Y ** 2) * (X <= Y)).sum() / 1000 ** 2
assert abs(VAL - (math.e - 1) / 2) < 2e-3
TRI = [(0, 0), (1, 1), (0, 1)]
ALT = ("Two copies of the triangle with corners (0, 0), (1, 1) and (0, 1), above the diagonal of the unit square. "
       "Left: a vertical segment at one x runs from the diagonal y = x up to y = 1. Right: a horizontal segment at "
       "one y runs from the y-axis to the diagonal x = y.")


@figure("n2-order-swap", size=(4.4, 2.1), panels=2, alt=ALT)
def swap(a, b):
    for c in (a, b):
        c.axes(0, 1.15, 0, 1.15, xticks=[1], yticks=[1])
        c.region(TRI, color="accent", k=0.85, edge="ink")
        c.label((0.3, 0.75), "T", pos="center", size="small")
    a.segment((0.55, 0.55), (0.55, 1), color="accent", width=1.1)
    a.label((0.55, 0.55), "y = x", pos="below right", size="small")
    a.caption = "$x$ fixed, $x \\le y \\le 1$"
    b.segment((0, 0.45), (0.45, 0.45), color="accent", width=1.1)
    b.label((0.45, 0.45), "x = y", pos="below right", size="small")
    b.caption = "$y$ fixed, $0 \\le x \\le y$"
