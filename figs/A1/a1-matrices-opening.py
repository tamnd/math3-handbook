"""A1, Chapter 3, fig:matrices-opening. One matrix acts on the whole plane.

(a) The square grid, the unit square and e1, e2. (b) The map (x, y) -> (2x - y, x + y), which is the matrix with the
columns (2, 1) and (-1, 1). The method: the program applies the map to e1 and e2, checks that the results are the
columns of the matrix, and draws the image of the grid as the lattice of the two columns, so the grid lines stay
straight, parallel and evenly spaced.
"""

from c3kit import plane

from mhb.figlib import FULL, figure
from mhb.figlib.linalg import unit_square


def f(x, y):
    return (2 * x - y, x + y)


M = [[2, -1], [1, 1]]
assert f(1, 0) == (2, 1) and f(0, 1) == (-1, 1)                    # the columns are the images of e1 and e2
assert all(f(x, y) == (M[0][0] * x + M[0][1] * y, M[1][0] * x + M[1][1] * y) for x in range(-3, 4) for y in range(-3, 4))
WINDOW = (-2.2, 3.2, -1.2, 2.6)


ALT = ("(a) A square grid and the shaded unit square on arrows e1 and e2. (b) A slanted grid and a shaded "
       "parallelogram on arrows A e1, up to the right, and A e2, up to the left.")


@figure("a1-matrices-opening", size=(FULL, 2.2), panels=2, alt=ALT)
def opening(a, b):
    plane(a, window=WINDOW)
    unit_square(a)
    a.caption = "before"
    plane(b, M, window=WINDOW)
    unit_square(b, M, area=False)
    b.caption = r"after $(x, y) \mapsto (2x - y,\, x + y)$"
