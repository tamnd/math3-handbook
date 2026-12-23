"""P8, Chapter 2, fig:rvd-cut. The factor 2 a / (pi (1 - cos a)) of the rounding for the largest cut.

The program finds the minimum by bisection for the zero of k(a) = 1 - cos a - a sin a on [pi/2, pi], and checks the
value 0.8786 and the angle 133.6 degrees of the caption against a fine grid.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def factor(a):
    return 2 * a / (math.pi * (1 - np.cos(a)))


lo, hi = math.pi / 2, math.pi
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if 1 - math.cos(mid) - mid * math.sin(mid) < 0 else (lo, mid)
BEST = math.degrees(lo)
LOW = float(factor(lo))
assert math.isclose(BEST, 133.6, abs_tol=0.05) and math.isclose(LOW, 0.8786, abs_tol=5e-5)
grid = np.radians(np.linspace(0.1, 180, 180001))
assert np.all(factor(grid) >= LOW - 1e-12)

ALT = ("One curve over the angles from 40 to 180 degrees. It falls from 1.9 at 40 degrees to 1 at 90 degrees, has its "
       "minimum 0.8786 at 133.6 degrees, and rises again to 1 at 180 degrees. A dashed line marks the height 1.")


@figure("p8-rvd-cut", size=(FULL, 1.9), aspect="auto", alt=ALT)
def cut(c):
    c.axes(40, 187, 0.6, 2.0, xlabel=r"\alpha", ylabel="", xticks=[60, 90, 120, 150, 180], yticks=[1, 1.5],
           origin=(40, 0.6), over=0.03)
    c.helper((40, 1), (180, 1))
    c.helper((BEST, 0.6), (BEST, LOW))
    c.curve([(float(x), float(factor(math.radians(x)))) for x in np.linspace(40, 180, 141)], color="accent")
    c.point((BEST, LOW), color="accent", r=2.0)
    c.label((BEST, LOW), "0.8786", pos="below right", size="footnotesize")
