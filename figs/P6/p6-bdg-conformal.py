"""P6, Chapter 4, fig:bdg-conformal. A complex Brownian path and its image under the exponential map.

A complex Brownian motion Z = B^1 + i B^2 from 0 on [0, 4] with 4000 steps, from numpy's default generator with the
seed 58 (the rows of paths(rng, 2, 4000, 4)). (a) The path, with the lines Im z = pi and Im z = -pi (dashed). (b) The
image e^Z from 1. The lines Im z = pi and -pi map to the negative real axis, so the image crosses it when Im Z crosses
pi. The program checks that the path crosses the line Im z = pi.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _bdg import paths

P = paths(np.random.default_rng(58), 2, 4000, 4.0)
X, Y = P[0], P[1]
W = np.exp(X + 1j * Y)

assert Y.max() > math.pi + 0.5 and Y.min() > -2 and -1.2 < X.min() and X.max() < 1.2
assert np.abs(W).max() < 3 and np.abs(W).min() > 0.3

ALT = ("Two panels. The first one shows a ragged planar path from the origin that moves up and crosses the dashed "
       "horizontal line at the height pi, with a second dashed line at the height minus pi below it. The path "
       "ends above the upper line. The second one shows the image path from the point 1. It winds counterclockwise "
       "around the origin without reaching it, crosses the negative real axis, and ends below it.")


@figure("p6-bdg-conformal", size=(FULL, 2.6), panels=2, share=False, ratios=(0.6, 1), aspect="equal", alt=ALT)
def conformal(a, b):
    a.axes(-1.5, 1.5, -3.5, 4.8, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[-2, 2, 4], over=0.2,
           zero="")
    a.path([(-1.5, math.pi), (1.5, math.pi)], color="muted", width=0.5, dash="dashed")
    a.path([(-1.5, -math.pi), (1.5, -math.pi)], color="muted", width=0.5, dash="dashed")
    a.curve([(round(float(x), 3), round(float(y), 3)) for x, y in zip(X[::2], Y[::2])], color="series1", width=0.4)
    a.point((0, 0), color="ink", r=1.4)
    a.point((float(X[-1]), float(Y[-1])), color="series2", r=1.4)
    b.axes(-3, 3, -3, 3, xlabel="x", ylabel="y", xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2], over=0.2)
    b.curve([(round(float(w.real), 3), round(float(w.imag), 3)) for w in W[::2]], color="series1", width=0.4)
    b.point((1, 0), color="ink", r=1.4)
    b.point((float(W[-1].real), float(W[-1].imag)), color="series2", r=1.4)
