"""P6, Chapter 6, fig:wsol-reflection. The solutions X and -X of Tanaka's equation with the same Brownian motion.

The path X of ex:wsol-tanaka-path (seed 2027, 2000 steps on [0, 1], examples/P6/weaksolutions). (a) X (solid) and
-X (dashed). (b) The left sums of sgn(X) dX (solid) and of sgn(-X) d(-X) (dashed). On the grid they differ only by
the first step, where X = 0 and sgn(0) = -1 for both: the gap is 2 X_h = 0.0474, the value of TestTanakaPath.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _wsol import normals, tanaka_b, thin

N = 2000
T = np.linspace(0, 1, N + 1)
X = np.concatenate([[0.0], np.cumsum(math.sqrt(1 / N) * normals(2027, N))])
B, BM = tanaka_b(X), tanaka_b(-X)

assert abs((BM - B)[1:] - 2 * X[1]).max() < 1e-12 and abs(float(2 * X[1]) - 0.0474) < 5e-5
assert -0.5 < X.min() and X.max() < 1.2 and -0.85 < B.min() and BM.max() < 0.35

ALT = ("Two panels. The first one shows a ragged path X from 0 to about 0.43 and its mirror image -X, dashed, from 0 "
       "to about -0.43. The second one shows two paths that lie almost on top of each other, a solid one and a "
       "dashed one a little above it, ending near -0.38 and -0.33.")


@figure("p6-wsol-reflection", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def reflection(a, b):
    a.axes(0, 1, -1.2, 1.2, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-1, -0.5, 0.5, 1], over=0.06,
           origin=(0, -1.2), zero="")
    a.path([(0, 0), (1, 0)], color="muted", width=0.3)
    a.curve(thin(T, X, 300), color="series1", width=0.5)
    a.curve(thin(T, -X, 300), color="series2", width=0.5, dash="dashed")
    b.axes(0, 1, -0.9, 0.9, xlabel="t", ylabel="B_t", xticks=[0.5, 1], yticks=[-0.5, 0.5], over=0.06,
           origin=(0, -0.9), zero="")
    b.path([(0, 0), (1, 0)], color="muted", width=0.3)
    b.curve(thin(T, B, 300), color="series1", width=0.5)
    b.curve(thin(T, BM, 300), color="series2", width=0.5, dash="dashed")
