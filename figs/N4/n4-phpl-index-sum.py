"""N4, Chapter 11, fig:phpl-index-sum. The index of a large circle as the sum of the indices inside.

The damped Duffing field (y, x - x^3 - y/4). Arrows of length 0.32 at 24 points of the circle of radius 2 (accent)
and of length 0.17 at 8 points of each circle of radius 0.3 about (-1, 0), (0, 0) and (1, 0) (dark). The program
checks with the turning angles of alg:phpl-index, on 256 points as in ex:phpl-index-sum, that the large circle has
the index 1 and the small ones +1, -1, +1.
"""

import numpy as np
from n4kit import frame
from phplkit import circle_points, field_arrows, turning_index

from mhb.figlib import WIDE, figure, style


def duff(p):
    return np.array([p[1], p[0] - p[0] ** 3 - 0.25 * p[1]])


assert round(turning_index(duff, circle_points((0, 0), 2.0, 256)), 9) == 1
for x, want in ((-1, 1), (0, -1), (1, 1)):
    assert round(turning_index(duff, circle_points((x, 0), 0.3, 256)), 9) == want

ALT = ("A large circle with accent arrows that turn once around as one goes around it. Inside are three small "
       "circles on the x axis at -1, 0 and 1 with dark arrows, labelled +1, -1 and +1.")


@figure("n4-phpl-index-sum", size=(WIDE, 2.6), alt=ALT)
def index_sum(c):
    frame(c, -2.6, 2.6, -2.5, 2.5)
    c.circle((0, 0), 2.0, color="accent", width=style.CTRL)
    field_arrows(c, duff, circle_points((0, 0), 2.0, 24), 0.32, color="accent")
    for x, lab in ((-1, "+1"), (0, "-1"), (1, "+1")):
        c.circle((x, 0), 0.3, color="ink", width=style.CONSTR)
        field_arrows(c, duff, circle_points((x, 0), 0.3, 8), 0.17, color="ink", width=style.CTRL)
        c.point((x, 0), color="ink", hollow=(x == 0), r=1.5)
        c.label((x, -0.55), lab, pos="center", size="footnotesize", halo=True)
    c.label((1.55, 1.75), "1", pos="center", color="accent", size="footnotesize", halo=True)
