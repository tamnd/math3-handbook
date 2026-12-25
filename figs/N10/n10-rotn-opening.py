"""N10, Chapter 6, fig:rotn-opening. The devil's staircase of the Arnold family at K = 1: the rotation number of
F(x) = x + omega + (1 / 2 pi) sin 2 pi x against omega in [0, 1].

The rotation numbers come from orbits of 2000 steps at 1201 values of omega, with the error less than 1/2000. The
program finds the steps at 0, 1/2, 1/3 and 2/5 by bisection (alg:rotn-tongue), checks the widths quoted in the
caption, 1 / 2 pi for the step at 0, 0.0740, 0.0306 and 0.0102, and checks that the computed curve is
nondecreasing and equal to 1/2 on the step at 1/2, up to the error.
"""

import math

import numpy as np
from n10rotn import rho_curve, tongue

from mhb.figlib import WIDE, figure, style

N = 2000
W = np.linspace(0, 1, 1201)
R = rho_curve(W, 1.0, N)
assert np.all(np.diff(R) > -2 / N)
STEPS = {(0, 1): tongue(0, 1, 1.0), (1, 2): tongue(1, 2, 1.0), (1, 3): tongue(1, 3, 1.0),
         (2, 5): tongue(2, 5, 1.0)}
a, b = STEPS[(0, 1)]
assert abs(b - 1 / (2 * math.pi)) < 1e-3 and abs(a + 1 / (2 * math.pi)) < 1e-3
a, b = STEPS[(1, 2)]
assert abs(a - 0.4630) < 2e-4 and abs(b - 0.5370) < 2e-4, (a, b)
for (p, q), want in (((1, 2), 0.0740), ((1, 3), 0.0306), ((2, 5), 0.0102)):
    a, b = STEPS[(p, q)]
    assert abs(b - a - want) < 2e-4, (p, q, b - a)
inside = (W > STEPS[(1, 2)][0] + 1e-3) & (W < STEPS[(1, 2)][1] - 1e-3)
assert np.all(np.abs(R[inside] - 0.5) < 1 / N)

ALT = ("A nondecreasing staircase from (0, 0) to (1, 1) mostly below the dashed diagonal on the left half and mostly "
       "above it on the right half; only around the middle step it is the other way round. Flat steps sit at the "
       "heights 0, 1/3, 1/2, 2/3 and 1, the one at 1/2 the widest in the middle, with many smaller steps between "
       "them.")


@figure("n10-rotn-opening", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def opening(c):
    c.view(-0.08, 1.1, -0.08, 1.1)
    c.axes(0, 1, 0, 1, xlabel="\\omega", ylabel="\\rho", xticks=[0.5, 1], yticks=[1 / 3, 0.5, 2 / 3, 1],
           yticklabels=["\\tfrac13", "\\tfrac12", "\\tfrac23", "1"], over=0.05)
    c.path([(0, 0), (1, 1)], color="muted", width=style.CTRL, dash="dashed")
    c.path(list(zip(W, R)), color="accent", width=style.CURVE)
