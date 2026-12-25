"""N7, Chapter 12, fig:lcvx-seminorms. The sets p < 1 for three seminorms on R^2.

Left: p_1(x) = |x_1|, a strip. Middle: p_2(x) = (|x_1| + |x_2|)/2, a square with corners (+-2, 0) and (0, +-2).
Right: max(p_1, p_2), the hexagon with corners (+-1, +-1) and (0, +-2). The program checks the corners of the hexagon
against the two inequalities on a grid of points.
"""

import numpy as np

from mhb.figlib import FULL, figure

L = 2.4
SQUARE = [(2, 0), (0, 2), (-2, 0), (0, -2)]
HEX = [(1, 1), (0, 2), (-1, 1), (-1, -1), (0, -2), (1, -1)]

_g = np.linspace(-2.5, 2.5, 201)
_X, _Y = np.meshgrid(_g, _g)
_both = (np.abs(_X) < 1) & ((np.abs(_X) + np.abs(_Y)) / 2 < 1)
_hex = (np.abs(_X) < 1) & (np.abs(_Y) < 2 - np.abs(_X))
assert np.array_equal(_both, _hex)
assert all(abs(x) <= 1 and (abs(x) + abs(y)) / 2 <= 1 + 1e-12 for x, y in HEX)

ALT = ("Three panels, each with the x_1 and x_2 axes. Left: a shaded vertical strip between x_1 = -1 and x_1 = 1 "
       "that goes on without end up and down. Middle: a shaded square turned by 45 degrees, with corners at 2 and "
       "-2 on both axes. Right: the shaded part common to the strip and the square, a hexagon with two corners "
       "on the x_2 axis at 2 and -2 and four corners at x_1 = 1 or -1.")


def frame(c):
    c.axes(-L, L, -L, L, xlabel="x_1", ylabel="x_2", xticks=[-1, 1], yticks=[-2, 2], origin=(0, 0), over=0.25,
           zero="", halo=True)


@figure("n7-lcvx-seminorms", size=(FULL, 1.9), panels=3, aspect="equal", alt=ALT)
def seminorms(a, b, c):
    frame(a)
    a.region([(-1, -L), (1, -L), (1, L), (-1, L)], color="series1")
    a.path([(-1, -L), (-1, L)], color="series1", dash="dashed", width=0.8)
    a.path([(1, -L), (1, L)], color="series1", dash="dashed", width=0.8)
    a.caption = r"$p_1 < 1$"
    frame(b)
    b.region(SQUARE, color="series1")
    b.path(SQUARE, color="series1", dash="dashed", width=0.8, closed=True)
    b.caption = r"$p_2 < 1$"
    frame(c)
    c.region(HEX, color="series1")
    c.path(HEX, color="series1", dash="dashed", width=0.8, closed=True)
    c.caption = r"$\max(p_1, p_2) < 1$"
