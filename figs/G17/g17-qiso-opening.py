"""G17, Chapter 2, fig:qiso-opening.

The points of Z^2 in the squares [-n, n]^2 for n = 3, 9 and 27, drawn with one size of the square and one size of the
dots. In the last panel the distance of two neighbours on the page is about the diameter of a dot, so the picture looks
like a full square.
"""

import numpy as np

from mhb.figlib import FULL, figure

ALT = ("Three squares of the same size with grids of dots of one size. The first has 7 dots in a row, the second 19, "
       "and the third 55, so that its dots almost touch and it looks like a full grey square.")


@figure("g17-qiso-opening", size=(FULL, 1.95), panels=3, alt=ALT)
def opening(a, b, c):
    for panel, n in ((a, 3), (b, 9), (c, 27)):
        pts = [(x / n, y / n) for x in range(-n, n + 1) for y in range(-n, n + 1)]
        assert len(pts) == (2 * n + 1) ** 2
        panel.view(-1.06, 1.06, -1.06, 1.06)
        panel.scatter(np.array(pts), color="series1", r=0.95)
