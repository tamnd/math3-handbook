"""P6, Chapter 9, fig:ltim-tanaka-sde. A solution of Tanaka's equation and its driving motion.

X is the Brownian path of seed 102 with 2^14 steps on [0, 1] (the generator of examples/P6/localtime), and B is the
left sums of sgn(X) dX, so that dX = sgn(X) dB on the grid. (a) X (solid) and -X (dashed): the left sums of
sgn(-X) d(-X) give the same B, up to the constant 2 X_{1/n} from the first step at X_0 = 0, where
sgn(0) = -1 acts. (b) |X| (solid), the sums L^0(X) of TanakaLocalTime (dashed) and B = |X| - L^0(X)
(dotted), which depend on X only through |X|. At t = 1, X_1 = -1.059 and L^0_1(X) = 0.871.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _ltim import path, sgn_integral, tanaka, thin

N = 1 << 14
T = np.linspace(0, 1, N + 1)
X = path(102, N)
B = sgn_integral(X)
LX = tanaka(X)

assert np.abs(sgn_integral(-X) - B - 2 * X[1])[1:].max() < 1e-12 and np.abs(np.abs(X) - LX - B).max() < 1e-12
assert abs(X[-1] + 1.059) < 1e-3 and abs(LX[-1] - 0.871) < 1e-3
assert -1.2 < X.min() and X.max() < 0.6 and -0.9 < B.min() and B.max() < 0.45

ALT = ("Two panels over the time from 0 to 1. The first one shows a ragged solid curve labelled X and its mirror "
       "image in the horizontal axis, dashed and labelled -X. The solid curve stays mostly above 0 up to t = 0.5, "
       "crosses 0 several times between 0.5 and 0.8, and ends near -1.06, while the dashed one ends near 1.06. The "
       "second one shows a solid ragged curve at or above 0 that ends near 1.06, a dashed curve that rises in steps "
       "from 0 to about 0.87, flat while the solid curve is away from 0, and a dotted ragged curve labelled B that "
       "falls to about -0.87 near t = 0.8 and ends near 0.19.")


@figure("p6-ltim-tanaka-sde", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def tanaka_sde(a, b):
    a.axes(0, 1, -1.2, 1.2, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-1, -0.5, 0.5, 1], over=0.06,
           origin=(0, -1.2), zero="")
    a.path([(0, 0), (1, 0)], color="muted", width=0.3)
    a.curve(thin(T, -X, 300), color="series2", width=0.5, dash="dashed")
    a.curve(thin(T, X, 300), color="series1", width=0.6)
    a.label((1, float(X[-1])), "X", pos="right")
    a.label((1, float(-X[-1])), "-X", pos="right")
    b.axes(0, 1, -1.0, 1.2, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-0.5, 0.5, 1], over=0.06,
           origin=(0, -1.0), zero="")
    b.path([(0, 0), (1, 0)], color="muted", width=0.3)
    b.curve(thin(T, np.abs(X), 300), color="series1", width=0.6)
    b.curve(thin(T, LX, 300), color="series2", width=0.8, dash="dashed")
    b.curve(thin(T, B, 300), color="series3", width=0.7, dash="dotted")
    b.label((1, float(B[-1])), "B", pos="right")
