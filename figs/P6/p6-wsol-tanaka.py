"""P6, Chapter 6, fig:wsol-tanaka. A path of X and the Brownian motion B that Tanaka's equation builds from it.

The path of ex:wsol-tanaka-path: 2000 steps on [0, 1] from SplitMix64 with the seed 2027, the Source of
examples/P6/weaksolutions. (a) The path X. (b) The left sums of sgn(X) dX, the path B. The program checks the end
values X_1 = 0.4349 and B_1 = -0.3821 of the test TestTanakaPath.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _wsol import normals, tanaka_b, thin

N = 2000
T = np.linspace(0, 1, N + 1)
X = np.concatenate([[0.0], np.cumsum(math.sqrt(1 / N) * normals(2027, N))])
B = tanaka_b(X)

assert round(float(X[-1]), 4) == 0.4349 and round(float(B[-1]), 4) == -0.3821
assert -0.5 < X.min() and X.max() < 1.2 and -0.85 < B.min() and B.max() < 0.3

ALT = ("Two panels. The first one shows a ragged path X on the time interval from 0 to 1. It goes below 0 to about "
       "-0.5, rises to about 1.1 and ends at about 0.43. The second one shows the path B built from it. It moves "
       "with X while X is positive and against X while X is negative, and ends at about -0.38.")


@figure("p6-wsol-tanaka", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def tanaka(a, b):
    a.axes(0, 1, -0.6, 1.2, xlabel="t", ylabel="X_t", xticks=[0.5, 1], yticks=[-0.5, 0.5, 1], over=0.06,
           origin=(0, -0.6), zero="")
    a.path([(0, 0), (1, 0)], color="muted", width=0.3)
    a.curve(thin(T, X, 300), color="series1", width=0.5)
    b.axes(0, 1, -0.9, 0.9, xlabel="t", ylabel="B_t", xticks=[0.5, 1], yticks=[-0.5, 0.5], over=0.06,
           origin=(0, -0.9), zero="")
    b.path([(0, 0), (1, 0)], color="muted", width=0.3)
    b.curve(thin(T, B, 300), color="series2", width=0.5)
