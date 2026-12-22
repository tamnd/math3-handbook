"""T3, Chapter 2, fig:anzf-factor. The size of X(sigma + it) for 1 <= t <= 100 on three lines.

Both axes are logarithmic. The program checks that |X| = 1 on the critical line, and that the values at t = 100 agree
with (t/2 pi)^(1/2 - sigma) to within 1 in 1000 (prop:anzf-factor-size)."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

from _anzf import factor

LINES = ((-0.5, "series1", "solid"), (0.5, "series2", "dashed"), (1.5, "series3", "dotted"))
U = np.linspace(0, 2, 201)
V = {s: np.log10(np.abs(factor(s + 1j * 10 ** U))) for s, _, _ in LINES}
assert np.abs(V[0.5]).max() < 1e-10
for s in (-0.5, 1.5):
    assert abs(10 ** V[s][-1] / (100 / (2 * math.pi)) ** (0.5 - s) - 1) < 1e-3

ALT = ("Three curves for t from 1 to 100 with logarithmic axes. The solid one rises to about 16 with slope 1, the "
       "dashed one is horizontal at height 1, and the dotted one falls to about 0.06 with slope -1. They cross near "
       "t = 6.3.")


@figure("t3-anzf-factor", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def the_factor(c):
    c.axes(0, 2, -1.3, 1.3, xlabel="t", ylabel="", origin=(0, -1.3), xticks=[0, 1, 2], xticklabels=["1", "10", "100"],
           yticks=[-1, 0, 1], yticklabels=["0.1", "1", "10"], over=0.06, zero="")
    for s, color, dash in LINES:
        c.curve(list(zip(U, V[s])), color=color, dash=dash, width=1.2)
    c.label((1.5, 0.95), r"\sigma = -\frac{1}{2}", pos="center", size="small", color="series1")
    c.label((1.78, 0.18), r"\sigma = \frac{1}{2}", pos="center", size="small", color="series2")
    c.label((1.5, -0.98), r"\sigma = \frac{3}{2}", pos="center", size="small", color="series3")
