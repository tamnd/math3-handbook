"""T3, Chapter 7, fig:anxf-opening. The difference psi(x) - x for 2 <= x <= 100 and the sums over 10 and 50 pairs of zeros.

The program checks psi(100) - 100 = -5.95 and the value 95.7762 of the formula at 100.5 with 10 pairs."""

import numpy as np

from _anxf import from_zeros, heights, jumps
from mhb.figlib import FULL, figure

G = heights(200)[:50]
assert abs(from_zeros(np.array([100.5]), G[:10])[0] - 95.7762) < 5e-5
assert abs(from_zeros(np.array([100.5]), G)[0] - 94.9050) < 5e-5
STEP = jumps(2, 100, lambda psi, x: psi - x)
assert abs(STEP[-1][1] + 5.955) < 0.01
X = np.linspace(2, 100, 1400)
ALT = ("A thin line with jumps for x from 2 to 100, between 2.2 and minus 7.6. A dashed curve waves around it and follows the larger "
       "steps. A solid curve follows nearly every jump.")


@figure("t3-anxf-opening", size=(FULL, 2.8), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 100, -8, 2.6, xlabel="x", ylabel="", xticks=[20, 40, 60, 80, 100], yticks=[-8, -6, -4, -2, 2], over=1.5, zero="",
           origin=(0, 0), bare=("x20", "x40", "x60", "x80", "x100"))
    for x in (20, 40, 60, 80, 100):
        c.label((x, -8), str(x), pos="below", size="footnotesize")
    c.curve(list(zip(X, from_zeros(X, G) - X)), color="series1", width=1.0)
    c.curve(list(zip(X, from_zeros(X, G[:10]) - X)), color="series2", dash="dashed", width=1.0)
    c.curve(STEP, color="ink", width=0.6)
