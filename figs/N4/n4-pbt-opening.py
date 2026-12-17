"""N4, Chapter 12, fig:pbt-opening. Orbits of the van der Pol system x' = y, y' = -x + (1 - x^2) y.

The cycle is the fixed point of the return map to the positive x axis (pbtkit.cycle, alg:pbt-poincare-map). The
program checks that it crosses the axis at x = 2.0086, that its period is 6.6633, both to four places, and that the
largest |x| on it is 2.009 to three places. One grey orbit starts at (0.1, 0) near the unstable equilibrium and
another far out at (-3.5, 3.5); the program checks that both come within 1e-3 of the cycle point on the axis.
"""

import numpy as np
from n4kit import draw_orbit, frame
from pbtkit import crossings, cycle, solve, vdp

from mhb.figlib import WIDE, figure, style

F = vdp(1.0)
S, T, CYC = cycle(F, (0, 0), (1, 0), 1.5, 2.5, 0.005)
assert abs(S - 2.0086) < 1e-4 and abs(T - 6.6633) < 1e-4, (S, T)
assert abs(np.abs(CYC[:, 0]).max() - 2.009) < 1e-3
INNER = crossings(F, (0, 0), (1, 0), 0.1, 0.005, 3)
assert abs(INNER[0][-1] - S) < 1e-3
OUTER = solve(F, (-3.5, 3.5), 20.0, 10000)
k = [i for i in range(1, len(OUTER)) if OUTER[i - 1, 1] > 0 >= OUTER[i, 1] and OUTER[i, 0] > 0]
assert abs(OUTER[k[-1], 0] - S) < 1e-3
BOX = (-3.8, 3.8, -3.8, 3.8)

ALT = ("A square window with the two axes. A closed accent loop, shaped like a slanted rounded parallelogram, crosses "
       "the horizontal axis near plus and minus 2. One grey orbit spirals out from a point near the origin to the "
       "loop, and another comes in from the upper left corner and winds onto it from outside.")


@figure("n4-pbt-opening", size=(WIDE, 2.7), alt=ALT)
def opening(c):
    frame(c, *BOX)
    draw_orbit(c, INNER[1][::6], BOX, at=0.25, color="muted")
    draw_orbit(c, OUTER[::6], BOX, at=0.12, color="muted")
    c.path([tuple(map(float, p)) for p in CYC[::6]], color="accent", width=style.CURVE, closed=True)
    c.point((0, 0), color="ink", r=2.0)
    c.label((BOX[1], 0), "x", pos="below left", size="footnotesize")
    c.label((0, BOX[3]), "y", pos="below right", size="footnotesize")
