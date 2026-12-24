"""N20, Chapter 9, fig:fefl-calibration. A flat disc and a dome from the side, with the constant vertical field.

The dome is part of a sphere through the unit circle. The program checks by integration that the flux through the dome is pi, and that
its area is larger.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PHI = 1.15
R = 1 / math.sin(PHI)
a = (np.arange(20000) + 0.5) * PHI / 20000
strip = 2 * math.pi * R * np.sin(a) * R * PHI / 20000
AREA, FLUX = strip.sum(), (strip * np.cos(a)).sum()
assert np.isclose(FLUX, math.pi) and np.isclose(AREA, 2 * math.pi * R * (R - math.cos(PHI) * R)) and AREA > 1.3 * math.pi
b = np.linspace(-PHI, PHI, 121)
LOW = R * math.cos(PHI)
DOME = np.stack([R * np.sin(b), R * np.cos(b) - LOW], axis=1)
assert np.allclose(DOME[[0, -1]], [(-1, 0), (1, 0)])
FIELD = 0.42
PLACES = np.linspace(-0.8, 0.8, 7)
ALT = ("Two panels. (a) A horizontal segment, the disc seen from the side, with seven equal arrows that point up from it at right angles. "
       "(b) An arc over the same segment, the dome, with the same seven arrows. At one point a dashed line shows the normal of the "
       "dome, which has an angle with the arrow.")


@figure("n20-fefl-calibration", size=(FULL * 0.95, 1.9), panels=2, share=True, ratios=[1, 1], alt=ALT)
def draw(one, two):
    one.segment((-1, 0), (1, 0), color="series1", width=2.0)
    for x in PLACES:
        one.arrow((x, 0), (x, FIELD), color="series2", width=1.0)
    two.segment((-1, 0), (1, 0), color="muted", width=0.6, dash="dashed")
    two.path(DOME, color="series1", width=2.0)
    for x in PLACES:
        y = math.sqrt(R * R - x * x) - LOW
        two.arrow((x, y), (x, y + FIELD), color="series2", width=1.0)
    x = PLACES[-1]
    y = math.sqrt(R * R - x * x) - LOW
    n = np.array([x, y + LOW]) / R
    two.segment((x, y), (x + FIELD * n[0], y + FIELD * n[1]), color="ink", width=0.9, dash="dashed")
    two.label((x + FIELD * n[0], y + FIELD * n[1]), "n", pos="right", gap=3)
    one.label((-1, 0), "D", pos="left", color="series1", gap=4)
