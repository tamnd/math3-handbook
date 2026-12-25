"""P6, Chapter 3, fig:itof-taylor. f(B_t) = e^{B_t} against the prediction of the chain rule.

The path of ex:itof-exp and of Section 2.1: 2000 steps on [0, 1] from SplitMix64 with the seed 2026, the Source of
examples/P6/itoformula. (a) The path. (b) The change e^{B_t} - 1, the running left sum of e^B dB (the chain rule), and
that sum plus half the running sum of e^B dt (Itô's formula). The program checks the numbers of ex:itof-exp.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _itof import normals, thin

N = 2000
T = np.linspace(0, 1, N + 1)
B = np.concatenate([[0.0], np.cumsum(math.sqrt(1 / N) * normals(2026, N))])
E = np.exp(B)
CHANGE = E - 1
FIRST = np.concatenate([[0.0], np.cumsum(E[:-1] * np.diff(B))])
SECOND = np.concatenate([[0.0], np.cumsum(0.5 * E[:-1] / N)])

assert round(float(B[-1]), 4) == -0.0520 and round(float(CHANGE[-1]), 4) == -0.0507
assert round(float(FIRST[-1]), 4) == -0.7394 and round(float(SECOND[-1]), 4) == 0.7033
assert -0.2 < B.min() and B.max() < 0.8
assert -0.8 < min(FIRST.min(), CHANGE.min()) and max(CHANGE.max(), (FIRST + SECOND).max()) < 1.1

ALT = ("Two panels. The first one shows a ragged Brownian path on the time interval from 0 to 1 that rises to about "
       "0.7 near the middle and comes back to about 0 at the end. The second one shows three curves: the solid "
       "change of e to the B, which rises to about 1 and comes back to 0; a dotted curve that follows it closely; "
       "and a dashed curve that drifts below them and ends near -0.74.")


@figure("p6-itof-taylor", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def taylor(a, b):
    a.axes(0, 1, -0.2, 0.8, xlabel="t", ylabel="B_t", xticks=[0.5, 1], yticks=[0.4, 0.8], over=0.06,
           origin=(0, -0.2), zero="")
    a.path([(0, 0), (1, 0)], color="muted", width=0.3)
    a.curve(thin(T, B, 300), color="series1", width=0.5)
    b.axes(0, 1, -0.8, 1.1, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-0.5, 0.5, 1], over=0.06,
           origin=(0, -0.8), zero="")
    b.path([(0, 0), (1, 0)], color="muted", width=0.3)
    b.curve(thin(T, CHANGE, 300), color="series1", width=0.7)
    b.curve(thin(T, FIRST, 300), color="series2", width=0.7, dash="dashed")
    b.curve(thin(T, FIRST + SECOND, 300), color="series3", width=0.7, dash="dotted")
