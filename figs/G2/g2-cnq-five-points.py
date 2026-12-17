"""G2, Chapter 6, fig:cnq-five-points. Five points and the one conic through them.

The points (0, 0), (3, 1), (1, 3), (-1, 2) and (2, -1), no three on a line, give the 5 by 6 matrix with rows
(x^2, 2xy, y^2, 2x, 2y, 1). Its null space is spanned by (22, 10, 22, -35, -35, 0), so the conic is
22x^2 + 20xy + 22y^2 - 70x - 70y = 0, or 11x^2 + 10xy + 11y^2 - 35x - 35y = 0 as in the text, an ellipse since
22 * 22 - 10 * 10 > 0. The program checks this.
"""

from fractions import Fraction

import numpy as np
from cnqkit import through, trace, value

from mhb.figlib import figure

PTS = [(0, 0), (3, 1), (1, 3), (-1, 2), (2, -1)]
Q = (22, 10, 22, -35, -35, 0)
assert all(value(Q, Fraction(x), Fraction(y)) == 0 for x, y in PTS)
assert np.allclose(through(PTS), np.array(Q) / -35)
assert Q[0] * Q[2] - Q[1] ** 2 > 0
BOX = (-1.6, 3.6, -1.6, 3.6)

ALT = ("Five points in the plane, labelled P1 to P5, with no three on a line, and the tilted ellipse that passes "
       "through all five.")


@figure("g2-cnq-five-points", size=(2.6, 2.4), alt=ALT)
def five_points(c):
    c.view(*BOX)
    for piece in trace(Q, BOX):
        c.curve(piece)
    for k, (p, pos) in enumerate(zip(PTS, ("below left", "right", "above", "left", "below right")), 1):
        c.point(p, f"P_{k}", pos=pos)
