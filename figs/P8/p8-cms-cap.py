"""P8, Chapter 3, fig:cms-cap. The cone over a cap and a ball of radius sqrt(1 - eps^2) that contains it.

The centre u of the cap points up and eps = 0.45. The program checks the radius 0.893, that the edge of the cap is on
the dashed circle, and that a grid of points of the cone is in the ball.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

EPS = 0.45
RHO = math.sqrt(1 - EPS**2)
assert math.isclose(RHO, 0.893, abs_tol=5e-4)
A0 = math.asin(EPS)
ANGLES = np.linspace(A0, math.pi - A0, 61)
CAP = np.stack([np.cos(ANGLES), np.sin(ANGLES)], axis=1)
CENTRE = np.array([0, EPS])
assert math.isclose(np.linalg.norm(CAP[0] - CENTRE), RHO)
for r in np.linspace(0, 1, 51):
    assert np.all(np.linalg.norm(r * CAP - CENTRE, axis=1) <= RHO + 1e-12)

ALT = ("A unit circle with a cap at the top. The cone from the centre 0 of the circle to the cap is "
       "shaded, and an arrow u goes from 0 to the top of the cap. A horizontal chord joins the two ends of the cap. A "
       "dashed circle with a smaller radius and the higher centre epsilon u passes through these ends and contains "
       "the cone.")


@figure("p8-cms-cap", size=(0.62 * FULL, 2.1), alt=ALT)
def cap(c):
    c.view(-1.15, 1.15, -1.1, 1.42)
    c.polygon([(0, 0)] + [tuple(p) for p in CAP], fill=tint("accent", 0.78), color="accent", width=0.6)
    c.circle((0, 0), 1, color="ink", width=0.7)
    c.curve([tuple(p) for p in CAP], color="accent", width=1.6)
    c.circle((0, EPS), RHO, color="ink", width=0.8, dash="dashed")
    c.segment(tuple(CAP[0]), tuple(CAP[-1]), color="muted", width=0.5)
    c.arrow((0, 0), (0, 1), color="ink", width=0.8)
    c.label((0, 1), "u", pos="below right")
    c.point((0, 0), color="ink")
    c.label((0, 0), "0", pos="below")
    c.point((0, EPS), color="ink")
    c.label((0, EPS), r"\varepsilon u", pos="below right", color="ink")
