"""P8, Chapter 8, fig:gcp-smooth. The maximum of x and 0 and two smooth versions.

The program checks max(x, 0) <= F(x) <= max(x, 0) + (log 2) / b for F(x) = log(e^(bx) + 1) / b on a grid, with the
largest distance at x = 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

GRID = np.linspace(-2.5, 2.5, 201)
CURVES = {}
for b in (1, 3):
    f = np.log1p(np.exp(b * GRID)) / b
    gap = f - np.maximum(GRID, 0)
    assert np.all(gap > 0) and np.all(gap <= math.log(2) / b + 1e-12) and np.argmax(gap) == 100
    CURVES[b] = f

ALT = ("Three functions of x from -2.5 to 2.5. The solid one is 0 for negative x and then the line y = x, with a "
       "corner at 0. The dashed and the dotted curve have no corner and are above it. The dotted one is nearer.")


@figure("p8-gcp-smooth", size=(0.8 * FULL, 1.7), aspect="auto", alt=ALT)
def smooth(c):
    c.axes(-2.5, 2.5, 0, 2.7, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[1, 2], over=0.08)
    c.curve([(-2.5, 0), (0, 0), (2.5, 2.5)], color="ink", width=1.3)
    for b, dash in ((1, "dashed"), (3, "dotted")):
        c.curve([(float(x), float(y)) for x, y in zip(GRID, CURVES[b])], color="accent", width=1.1, dash=dash)
