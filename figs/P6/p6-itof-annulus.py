"""P6, Chapter 3, fig:itof-annulus. The annulus of ex:itof-annulus in the plane, with one path.

The circles of radius 1/2 and 4 about 0, the start (1, 0), and a planar Brownian path from it with the time step
2 * 10^-4, from numpy's default generator with the seed 6, run until it leaves the annulus. The program checks that
the path reaches the inner circle first and the probability 3/7 of the example for dimension 3.
"""

import math
from fractions import Fraction

import numpy as np
from mhb.figlib import figure

RNG = np.random.default_rng(6)
H = 2e-4
X = np.array([1.0, 0.0])
PTS = [X.copy()]
while 0.5 < math.hypot(*X) < 4:
    X = X + math.sqrt(H) * RNG.standard_normal(2)
    PTS.append(X.copy())
PTS = np.array(PTS)
HIT = PTS[-1]

assert math.hypot(*HIT) <= 0.5 + 0.05 and len(PTS) < 10000 and np.hypot(PTS[:, 0], PTS[:, 1]).max() < 2.5
assert Fraction(1 - Fraction(1, 4), 2 - Fraction(1, 4)) == Fraction(3, 7)

KEEP = PTS[::4].tolist() + [HIT.tolist()]
LINE = [(round(p[0], 4), round(p[1], 4)) for p in KEEP]

ALT = ("Two circles about a central point 0: a small one of radius one half and a large one of radius 4. A dot "
       "marks the start at the distance 1 from 0. A ragged path leaves the start, wanders out to about the distance "
       "2.4 and comes back to end on the small circle, where a second dot marks the exit point.")


@figure("p6-itof-annulus", size=(2.6, 2.6), alt=ALT)
def annulus(c):
    c.circle((0, 0), 4, color="ink", width=0.7)
    c.circle((0, 0), 0.5, color="series2", width=0.9)
    c.point((0, 0), "0", pos="below", r=1.2)
    c.curve(LINE, color="series1", width=0.4)
    c.point((1, 0), pos="below right", r=1.6)
    c.label((1, 0), r"\lvert x \rvert = 1", pos="below right", size="footnotesize")
    c.point((round(float(HIT[0]), 4), round(float(HIT[1]), 4)), color="series2", r=1.6)
    c.label((0, 4), r"b = 4", pos="above", size="footnotesize")
    c.label((0, -0.5), r"a = \tfrac12", pos="below", color="series2", size="footnotesize")
