"""C8, Chapter 11, fig:kam-opening. The kicked rotor at K = 0.97.

Dark: orbits along which tangent vectors grow slowly (invariant curves and islands). Light: one orbit of 200000 kicks
that starts next to the saddle (0, 0), with its mirror image. Accent: the periodic orbits of the rotation numbers
377/610 and -377/610, close to the two circles with the golden frequency. The program asserts that the light orbit does
not cross them.
"""

import math

import numpy as np
from kamkit import TWO_PI, cells, draw_cells, frame, golden, growth, orbits

from mhb.figlib import FULL, figure, style

K, N = 0.97, 150
q0 = np.concatenate([np.full(24, math.pi), np.full(16, 0.0)])
p0 = np.concatenate([np.linspace(-math.pi, math.pi, 24, endpoint=False) + 0.05, np.linspace(-math.pi, math.pi, 16, endpoint=False) + 0.03])
good = growth(K, q0, p0, 3000) < 0.01
Q, P = orbits(K, q0[good], p0[good], 1000)
REG = cells(Q, P, N) | cells(-Q, -P, N)
Q, P = orbits(K, [0.001], [0.001], 200000)
GOLD = golden(K)
gq, gp = np.array(GOLD).T
assert (P[:, 0] > np.interp(Q[:, 0], gq, gp)).all() and (P[:, 0] < -np.interp(TWO_PI - Q[:, 0], gq, gp)).all()
SEA = (cells(Q, P, N) | cells(-Q, -P, N)) - REG

ALT = ("A square with angle q from 0 to 2 pi and momentum p from -pi to pi. Dark closed loops lie around the center "
       "(pi, 0), with chains of small islands around them. A light grey zone of scattered cells surrounds them. Two "
       "accent wavy lines cross the square from left to right, one above and one below the center.")


@figure("c8-kam-opening", size=(FULL, 3.4), aspect="equal", alt=ALT)
def opening(c):
    c.view(-0.9, TWO_PI + 0.4, -math.pi - 0.6, math.pi + 0.3)
    draw_cells(c, SEA, N, k=0.8)
    draw_cells(c, REG, N, k=0.25)
    c.path(GOLD, color="accent", width=style.CURVE)
    c.path([(TWO_PI - a, -b) for a, b in GOLD], color="accent", width=style.CURVE)
    frame(c)
