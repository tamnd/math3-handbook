"""N2, Chapter 1, fig:rn-unit-balls.

The unit balls of three norms of the plane: (a) the 1-norm, a square on its corner; (b) the Euclidean norm, a disc;
(c) the max norm, a square.

The method: each boundary is a closed polygon or circle; the program checks that each drawn boundary point has norm 1
in its own norm, and that the balls are nested as the inequalities of the text say: the diamond inside the disc
inside the square.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

DIAMOND = [(1, 0), (0, 1), (-1, 0), (0, -1)]
SQUARE = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
CIRCLE = [(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)]
assert all(abs(abs(x) + abs(y) - 1) < 1e-12 for x, y in DIAMOND)
assert all(max(abs(x), abs(y)) == 1 for x, y in SQUARE)
assert all(abs(math.hypot(x, y) - 1) < 1e-12 for x, y in CIRCLE)
# nested: |x|_inf <= |x|_2 <= |x|_1, so {1-norm <= 1} lies in the disc, and the disc in the square
for t in np.linspace(0, 2 * math.pi, 361):
    x, y = math.cos(t), math.sin(t)
    assert max(abs(x), abs(y)) <= 1 + 1e-12 <= abs(x) + abs(y) + 2e-12
R = 1.75
ALT = ("Three panels, each with x and y axes and the points 1 and -1 marked on both. The first shows a shaded square "
       "standing on a corner, with corners at (1, 0), (0, 1), (-1, 0) and (0, -1). The second shows a shaded disc "
       "of radius 1. The third shows a shaded square with corners at (1, 1), (-1, 1), (-1, -1) and (1, -1).")


def frame(c):
    c.view(-R, R, -R, R)
    c.arrow((-R, 0), (R, 0), color="muted", width=0.5)
    c.arrow((0, -R), (0, R), color="muted", width=0.5)
    c.label((R, 0), "x", pos="below left")
    c.label((0, R), "y", pos="below left")
    for s in (1, -1):
        c.tick((s, 0), (0, 1))
        c.tick((0, s), (1, 0))
    c.label((1, 0), "1", pos="below right", size="small")
    c.label((0, 1), "1", pos="above left", size="small")


@figure("n2-unit-balls", size=(FULL, 1.95), panels=3, alt=ALT)
def unit_balls(a, b, c):
    for k, (cv, pts) in enumerate([(a, DIAMOND), (b, CIRCLE), (c, SQUARE)]):
        cv.region(pts)
        cv.path(pts, color="accent", width=1.2, closed=True)
        frame(cv)
    a.caption = r"$|x| + |y| \le 1$"
    b.caption = r"$\sqrt{x^2 + y^2} \le 1$"
    c.caption = r"$\max(|x|, |y|) \le 1$"
