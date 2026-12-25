"""C8, Chapter 11, fig:kam-rotor-large. The kicked rotor at K = 2.

Grey: one orbit of 100000 kicks from (0.1, 0), with p modulo 2 pi. Accent: orbits in the islands, those of the starts
along which tangent vectors grow slowly. The program asserts that the momentum of the orbit is more than 50 at some time.
"""

import math

import numpy as np
from kamkit import TWO_PI, cells, draw_cells, frame, growth, orbits

from mhb.figlib import FULL, figure

K, N = 2.0, 150
Q, P = orbits(K, [0.1], [0.0], 100000)
assert np.abs(P).max() > 50
SEA = cells(Q, P, N)
q0 = np.concatenate([np.linspace(math.pi, math.pi + 1.2, 12), np.full(24, math.pi)])
p0 = np.concatenate([np.zeros(12), np.linspace(-math.pi, math.pi, 24, endpoint=False)])
good = growth(K, q0, p0, 4000) < 0.004
Q, P = orbits(K, q0[good], p0[good], 1500)
REG = cells(Q, P, N) - SEA

ALT = ("A square with angle q from 0 to 2 pi and momentum p from -pi to pi. A light grey zone covers most of it. A white "
       "island around the center (pi, 0) contains accent loops, and a few small white islands lie elsewhere.")


@figure("c8-kam-rotor-large", size=(FULL, 3.4), aspect="equal", alt=ALT)
def large(c):
    c.view(-0.9, TWO_PI + 0.4, -math.pi - 0.6, math.pi + 0.3)
    draw_cells(c, SEA, N, k=0.72)
    draw_cells(c, REG, N, color="accent", k=0.1)
    frame(c)
