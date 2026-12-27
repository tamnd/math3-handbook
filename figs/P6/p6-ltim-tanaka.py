"""P6, Chapter 9, fig:ltim-tanaka. The three terms of Tanaka's formula on one path.

The path of ex:ltim-one-path (seed 2110, 2^16 steps on [0, 1], examples/P6/localtime). The curves are |B_t| (solid),
the left sums W_t of sgn(B) dB with sgn(0) = -1 (dashed) and L^0_t = |B_t| - W_t (dotted), the sums of
TanakaLocalTime. At t = 1, |B_1| = 0.0741, W_1 = -0.6841 and L^0_1 = 0.7582.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _ltim import STEPS, path, sgn_integral, tanaka, thin

X = path(2110)
T = np.linspace(0, 1, STEPS + 1)
W = sgn_integral(X)
LT = tanaka(X)

assert np.abs(np.abs(X) - W - LT).max() < 1e-9 and np.diff(LT).min() > -1e-12
assert abs(W[-1] + 0.6841) < 1e-4 and abs(LT[-1] - 0.7582) < 1e-4 and abs(abs(X[-1]) - 0.0741) < 1e-4
assert abs(W.min() + 0.7542) < 1e-4 and abs(W.max() - 0.7252) < 1e-4 and np.abs(X).max() < 1.14

ALT = ("Three curves over the time from 0 to 1. A solid ragged curve stays at or above 0 and rises to about 1.13 "
       "in the middle. A dashed ragged curve moves between about -0.75 and 0.73 and ends near -0.68. A dotted curve "
       "rises in steps from 0 and stays flat while the solid curve is away from 0; it ends near 0.76.")


@figure("p6-ltim-tanaka", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def tanaka_terms(c):
    c.axes(0, 1, -0.8, 1.2, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-0.5, 0.5, 1], over=0.06,
           origin=(0, -0.8), zero="")
    c.path([(0, 0), (1, 0)], color="muted", width=0.3)
    c.curve(thin(T, np.abs(X), 300), color="series1", width=0.6)
    c.curve(thin(T, W, 300), color="series2", width=0.6, dash="dashed")
    c.curve(thin(T, LT, 300), color="series3", width=0.8, dash="dotted")
