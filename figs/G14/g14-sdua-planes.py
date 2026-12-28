"""G14, Chapter 5, fig:sdua-planes. Two planes with one common point, and two planes with a common line.

The left pair does not fit into space, so the picture shows a part of each plane that ends at the common point.
"""

import numpy as np

from mhb.figlib import FULL, figure

# x_0 = x_1 = 0 and x_2 = x_3 = 0 have one common point in P^4: the four equations have the rank 4 in 5 variables.
assert np.linalg.matrix_rank(np.eye(5)[[0, 1, 2, 3]]) == 4
# Two planes in P^3 are two equations in 4 variables, with a line as the set of zeros.
assert 4 - np.linalg.matrix_rank(np.eye(4)[[0, 1]]) - 1 == 1


def flat(x, y, z):
    return (2.1 * x + 0.95 * y, 0.85 * y + 1.5 * z - 0.25 * x)


ALT = ("Two pictures. Left: two flat pieces of planes, Y_1 and Y_2, that touch in one marked point P and have no "
       "other common point. Right: two planes that cross each other in a marked line.")


@figure("g14-sdua-planes", size=(FULL, 1.95), alt=ALT)
def planes(c):
    p = (0.0, 0.0)
    a = [p, (-1.3, 1.0), (-3.6, 0.75), (-2.5, -0.55)]
    b = [p, (0.9, 1.35), (3.0, 0.95), (2.5, -1.0)]
    c.region(a, color="series1", k=0.82, edge="series1", width=0.8)
    c.region(b, color="series2", k=0.82, edge="series2", width=0.8)
    c.point(p, color="ink", r=2.6)
    c.label((0, -0.12), "P", pos="below", size="small")
    c.label((-2.0, 0.3), "Y_1", pos="center", color="series1", size="small")
    c.label((1.75, 0.3), "Y_2", pos="center", color="series2", size="small")
    o = 6.9

    def q(x, y, z):
        u, v = flat(x, y, z)
        return (o + u, v)

    # from the back to the front: the lower half and the right half of the planes, then the left half and the upper half
    down = [q(0, -1, 0), q(0, 1, 0), q(0.25, 1, -0.75), q(0.25, -1, -0.75)]
    right = [q(0, -1, 0), q(0, 1, 0), q(1, 1, 0), q(1, -1, 0)]
    left = [q(0, -1, 0), q(0, 1, 0), q(-1, 1, 0), q(-1, -1, 0)]
    up = [q(0, -1, 0), q(0, 1, 0), q(-0.25, 1, 0.75), q(-0.25, -1, 0.75)]
    for part, color in ((down, "series2"), (left, "series1"), (right, "series1"), (up, "series2")):
        c.region(part, color=color, k=0.8, edge=color, width=0.8)
    c.segment(q(0, -1, 0), q(0, 1, 0), color="ink", width=1.7)
