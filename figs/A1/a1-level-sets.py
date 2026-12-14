"""A1, Chapter 12, fig:level-sets. Level curves x^T S x = c of the three energies of fig:quadratic-surfaces.

(a) S = [[2, 1], [1, 2]]: ellipses for c = 1, 2, 4, 8 with their axes along (1, 1) and (-1, 1). (b) S = [[1, 0],
[0, -1]]: hyperbolas for c = 1, 4 and c = -1, -4, and the two lines y = x, y = -x where the energy is 0.
(c) S = [[1, 1], [1, 1]]: pairs of parallel lines x + y = +-sqrt(c) for c = 1, 4, and the line x + y = 0 where it
is 0. The method: c12kit.level_curve computes each curve in the principal axes and checks x^T S x = c on it.
"""

import numpy as np
from c12kit import axes2, level_curve

from mhb.figlib import FULL, figure, style

R = 2.4
A = np.array([[2, 1], [1, 2]])
B = np.array([[1, 0], [0, -1]])
C = np.array([[1, 1], [1, 1]])
ALT = ("Three panels of level curves: nested ellipses; hyperbolas around two crossing lines; parallel lines on both "
       "sides of one line.")


def draw(c, S, levels):
    for lev in levels:
        for piece in level_curve(S, lev, reach=2 * R):
            c.curve(piece, width=style.VECTOR if lev > 0 else style.CTRL,
                    dash="solid" if lev > 0 else "dashed")


@figure("a1-level-sets", size=(FULL, 2.0), panels=3, alt=ALT)
def level_sets(a, b, c):
    for k in (a, b, c):
        k.view(-R, R, -R, R)
        axes2(k, R)
    draw(a, A, (1, 2, 4, 8))
    draw(b, B, (1, 4, -1, -4))
    b.line((-R, -R), (R, R), color="ink")
    b.line((-R, R), (R, -R), color="ink")
    draw(c, C, (1, 4))
    c.line((-R, R), (R, -R), color="ink")
    a.caption = "ellipses"
    b.caption = "hyperbolas"
    c.caption = "parallel lines"
