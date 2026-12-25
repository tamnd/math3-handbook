"""N10, Chapter 12, fig:apm-opening. The standard map at K = 0.97.

The map is (theta, r) -> (theta + r + K sin theta, r + K sin theta) on the torus [0, 2 pi)^2 (apmkit). The program
follows 30 orbits for 800 steps each, started on the lines theta = 0 and theta = pi, and keeps those along which a
tangent vector grows slowly (the mean of log of the stretch per step below 0.02): invariant circles and islands,
drawn dark as the cells of a grid of 140 by 140 that they visit. The light cells are those of one orbit of 100000
steps from (0.001, 0.001), next to the hyperbolic fixed point (0, 0): the chaotic zone. In the accent are the 610 points of the periodic orbit of type 377/610 through
theta = pi, found by Newton's method; they lie close to the invariant circle with the golden rotation number, which
still exists at K = 0.97. The program checks that this orbit is a true orbit to 1e-8, that its residue is 0.08 to
two digits, between 0 and 1, and that its points form a graph over the circle: sorted by theta, the values of r
change by less than 0.3 from one point to the next.
"""

import math

import numpy as np

from apmkit import TWO_PI, orbit_points, periodic_orbit, portrait, residue, standard_lift
from chaokit import draw_cells

from mhb.figlib import FULL, figure, style

K = 0.97
N = 140
REG, SEA, NREG = portrait(K, 30, 800, N)
assert NREG == 18

GOLD = periodic_orbit(K, 377, 610, math.pi)
x, y = GOLD[-1], GOLD[-1] - GOLD[-2]
for _ in range(610):
    x, y = standard_lift(K, x, y)
assert abs(x - GOLD[-1] - TWO_PI * 377) < 1e-8 and abs(y - (GOLD[-1] - GOLD[-2])) < 1e-8
RES = residue(K, GOLD)
assert 0 < RES < 1 and round(RES, 2) == 0.08
GT, GR = orbit_points(GOLD, 377)
order = np.argsort(GT)
GT, GR = GT[order], GR[order]
assert np.max(np.abs(np.diff(GR))) < 0.3

ALT = ("The square [0, 2 pi] by [0, 2 pi] with dark grey curves: closed loops around (pi, 0) and (pi, 2 pi), chains "
       "of small islands, and a few wavy lines across; a light grey zone of scattered cells fills the space between "
       "them. An accent wavy line crosses the square from left to right near r = 3.9, lowest near theta = 1.8 and "
       "highest near theta = 5: an orbit that lies close to the invariant circle with the golden rotation number.")


@figure("n10-apm-opening", size=(FULL, 3.3), aspect="equal", alt=ALT)
def opening(c):
    c.view(-0.9, TWO_PI + 0.5, -0.6, TWO_PI + 0.5)
    draw_cells(c, SEA, 0, TWO_PI, 0, TWO_PI, N, N, color="ink", k=0.8)
    draw_cells(c, REG, 0, TWO_PI, 0, TWO_PI, N, N, color="ink", k=0.25)
    c.path([(0, 0), (TWO_PI, 0), (TWO_PI, TWO_PI), (0, TWO_PI)], color="muted", closed=True, width=style.AXIS)
    c.path(list(zip(GT, GR)), color="accent", width=style.CURVE)
    for t, s in ((0, "0"), (math.pi, r"\pi"), (TWO_PI, r"2\pi")):
        c.label((t, 0), s, pos="below", size="footnotesize")
        c.label((0, t), s, pos="left", size="footnotesize")
    c.label((TWO_PI / 2, -0.55), r"\theta", pos="below")
    c.label((-0.75, TWO_PI / 2), "r", pos="left")
