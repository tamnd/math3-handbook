"""T3, Chapter 7, fig:anxf-gibbs. The right side of the explicit formula near the prime 23 with 30, 100 and 300 pairs of zeros.

The program checks that the curves overshoot psi(23) after the jump and that all pass near the middle of the jump."""

from math import log

import numpy as np

from _anxf import from_zeros, heights, jumps
from mhb.figlib import FULL, figure

G = heights(600)
X = np.linspace(21.5, 24.5, 1201)
C = {n: from_zeros(X, G[:n]) for n in (30, 100, 300)}
STEP = jumps(21.5, 24.5, lambda psi, x: psi)
HIGH, BASE = STEP[-1][1], STEP[0][1]
assert abs(HIGH - BASE - log(23)) < 1e-9
MID = (HIGH + BASE) / 2
at = [float(from_zeros(np.array([23.0]), G[:n])[0]) for n in (30, 100, 300)]
over = [float(max(C[n][X > 23]) - HIGH) for n in (30, 100, 300)]
print(at, MID, over)
assert all(abs(v - MID) < 0.2 for v in at) and min(over) > 0.2
ALT = ("A thin step at x = 23 from 19.3 to 22.4. Three curves cross it near the middle, marked by a dot. The dotted curve is the "
       "flattest, the solid one the steepest. Each goes past the upper level after the step and below the lower level before it, "
       "and then waves around the level.")


@figure("t3-anxf-gibbs", size=(FULL, 2.8), aspect="auto", alt=ALT)
def gibbs(c):
    c.axes(21.5, 24.5, 18.5, 23.3, xlabel="x", ylabel="", xticks=[22, 23, 24], yticks=[19, 20, 21, 22, 23], origin=(21.5, 18.5),
           over=0.08, zero="")
    c.curve(STEP, color="ink", width=0.7)
    for n, color, dash in ((30, "series3", "dotted"), (100, "series2", "dashed"), (300, "series1", "solid")):
        c.curve(list(zip(X, C[n])), color=color, dash=dash, width=1.0)
    c.point((23, MID), color="ink", r=2.0)
