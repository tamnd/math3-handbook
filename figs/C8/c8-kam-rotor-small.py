"""C8, Chapter 11, fig:kam-rotor-small. The kicked rotor at K = 0.5, 40 starts.

The program asserts that the largest |p| of the orbit from (0.1, 0) during 100000 kicks is below 2 pi, and between
1.44 and 1.47 as the text says.
"""

import math

import numpy as np
from kamkit import TWO_PI, cells, draw_cells, frame, golden, orbits

from mhb.figlib import FULL, figure, style

K, N = 0.5, 190
_, P = orbits(K, [0.1], [0.0], 100000)
assert 1.44 < np.abs(P).max() < 1.47 < TWO_PI
q0 = np.concatenate([np.full(20, math.pi), np.full(20, 0.0)])
p0 = np.concatenate([np.linspace(-math.pi, math.pi, 20, endpoint=False) + 0.09, np.linspace(-math.pi, math.pi, 20, endpoint=False)])
Q, P = orbits(K, q0, p0, 1500)
REG = cells(Q, P, N)
GOLD = golden(K)

ALT = ("A square with angle q from 0 to 2 pi and momentum p from -pi to pi. Closed loops lie around the center (pi, 0) "
       "and form a large eye. Above and below it, wavy lines cross the square from left to right, two of them in the "
       "accent. Thin islands lie at the upper and lower edge.")


@figure("c8-kam-rotor-small", size=(FULL, 3.4), aspect="equal", alt=ALT)
def small(c):
    c.view(-0.9, TWO_PI + 0.4, -math.pi - 0.6, math.pi + 0.3)
    draw_cells(c, REG, N, k=0.3)
    c.path(GOLD, color="accent", width=style.CURVE)
    c.path([(TWO_PI - a, -b) for a, b in GOLD], color="accent", width=style.CURVE)
    frame(c)
