"""G17, Chapter 2, fig:qiso-cone.

The balls of radius n = 1, 4, 16 around 0 in Z^2 for the word metric |x| + |y|, scaled by 1/n, with 5, 41 and 545
points. They fill the square |u_1| + |u_2| <= 1, the unit ball of the asymptotic cone.
"""

import numpy as np

from mhb.figlib import FULL, figure

ALT = ("Three copies of a square that stands on a corner. The first contains 5 points, the four corners and the centre. "
       "The second contains a grid of 41 points, and the third a fine grid of 545 points that almost fills the square.")


@figure("g17-qiso-cone", size=(FULL, 1.95), panels=3, alt=ALT)
def cone(a, b, c):
    for panel, n, count, r in ((a, 1, 5, 1.7), (b, 4, 41, 1.7), (c, 16, 545, 1.2)):
        pts = [(x / n, y / n) for x in range(-n, n + 1) for y in range(-n, n + 1) if abs(x) + abs(y) <= n]
        assert len(pts) == count == 2 * n * n + 2 * n + 1
        panel.view(-1.08, 1.08, -1.08, 1.08)
        panel.path([(1, 0), (0, 1), (-1, 0), (0, -1)], color="ink", width=0.8, closed=True)
        panel.scatter(np.array(pts), color="series1", r=r)
