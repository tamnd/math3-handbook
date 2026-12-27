"""P6, Chapter 9, fig:ltim-skorokhod. The map of Skorokhod on a Brownian path.

The input is y = 0.3 + W for the Brownian path W of seed 94 with 2^12 steps on [0, 1] (the generator of
examples/P6/localtime). The curves are y (dotted), the pushing term l(t) = max(0, sup_{s <= t} (-y(s))) (dashed) and
the reflected path z = y + l >= 0 (solid). The term l is 0 until y first reaches 0, near t = 0.341, grows only when
z = 0, and ends at 1.1947 = -min y.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _ltim import path, skorokhod, thin

N = 1 << 12
T = np.linspace(0, 1, N + 1)
Y = 0.3 + path(94, N)
Z, L = skorokhod(Y)
FIRST = T[np.flatnonzero(L > 0)[0]]

assert abs(L[-1] - 1.1947) < 1e-4 and abs(Y.min() + 1.1947) < 1e-4 and abs(Y.max() - 0.7316) < 1e-4
assert abs(FIRST - 0.341) < 2e-3 and Z.min() >= 0 and np.all(np.diff(L)[Z[1:] > 1e-12] == 0)

ALT = ("Three curves over the time from 0 to 1. A dotted ragged curve starts at 0.3 and wanders down to about "
       "-1.19. A dashed curve stays at 0 until about t = 0.34, then rises in steps to about 1.19 and is flat in "
       "between. A solid ragged curve starts at 0.3 like the dotted one, never goes below 0, and touches 0 exactly "
       "where the dashed curve rises.")


@figure("p6-ltim-skorokhod", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def skorokhod_map(c):
    c.axes(0, 1, -1.3, 1.3, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-1, -0.5, 0.5, 1], over=0.06,
           origin=(0, -1.3), zero="")
    c.path([(0, 0), (1, 0)], color="muted", width=0.3)
    c.curve(thin(T, Y, 300), color="series3", width=0.7, dash="dotted")
    c.curve(thin(T, L, 300), color="series2", width=0.7, dash="dashed")
    c.curve(thin(T, Z, 300), color="series1", width=0.6)
    c.label((1, float(L[-1])), "l", pos="right")
    c.label((1, float(Z[-1])), "z", pos="right")
    c.label((1, float(Y[-1])), "y", pos="right")
