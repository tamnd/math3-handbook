"""C13, Chapter 1, fig:mcin-opening. One thousand uniform points in the unit square from numpy's generator with the
seed 2026. The points with x^2 + y^2 <= 1 are filled, the others hollow, and the arc of the quarter disc is drawn.
Checked: 1000 points in the square, and the fraction of filled points lies within four standard deviations of the
area 0.785398 of the quarter disc."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

RNG = np.random.default_rng(2026)
PTS = RNG.random((1000, 2))
INSIDE = PTS[(PTS ** 2).sum(axis=1) <= 1]
OUTSIDE = PTS[(PTS ** 2).sum(axis=1) > 1]
P = math.atan(1.0)
FRAC = len(INSIDE) / len(PTS)
assert len(PTS) == 1000 and len(INSIDE) + len(OUTSIDE) == 1000
assert PTS.min() >= 0 and PTS.max() < 1
assert abs(FRAC - P) <= 4 * math.sqrt(P * (1 - P) / 1000)

ALT = (f"A unit square with a quarter circle arc from the top left corner to the bottom right corner, and one "
       f"thousand dots. The {len(INSIDE)} dots under the arc are filled, and the {len(OUTSIDE)} dots in the corner "
       f"outside the arc are hollow.")


@figure("c13-mcin-opening", size=(2.6, 2.6), alt=ALT)
def draw(c):
    c.axes(0, 1, 0, 1, xlabel="x", ylabel="y", xticks=[0, 1], yticks=[0, 1], over=0.12)
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted")
    c.scatter(INSIDE, color="accent", r=1.1)
    for p in OUTSIDE:
        c.point(tuple(p), hollow=True, r=1.1, color="ink")
    t = np.linspace(0, math.atan(1.0) * 2, 120)
    c.curve(np.c_[np.cos(t), np.sin(t)], color="ink")
