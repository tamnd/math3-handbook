"""A1, Chapter 3, fig:map-gallery. Five maps of the plane on a house.

The rotation by 90 degrees, the reflection in the line y = x, the shear [[1, 1], [0, 1]], the stretch by 2 along the
x axis and the projection onto the x axis. The method: each picture is the matrix times each corner of the house; the
program checks each matrix on e1 and e2 against the map it names (for the rotation, against cos and sin of 90
degrees).
"""

import math

from c3kit import house, plane

from mhb.figlib import FULL, figure

c90, s90 = round(math.cos(math.pi / 2)), round(math.sin(math.pi / 2))
MAPS = [
    ("rotation", [[c90, -s90], [s90, c90]]),
    ("reflection", [[0, 1], [1, 0]]),
    ("shear", [[1, 1], [0, 1]]),
    ("stretch", [[2, 0], [0, 1]]),
    ("projection", [[1, 0], [0, 0]]),
]


def col(M, j):
    return (M[0][j], M[1][j])


# each matrix sends e1 and e2 where its map sends them
assert col(MAPS[0][1], 0) == (0, 1) and col(MAPS[0][1], 1) == (-1, 0)     # a quarter turn
assert col(MAPS[1][1], 0) == (0, 1) and col(MAPS[1][1], 1) == (1, 0)      # swap of x and y
assert col(MAPS[2][1], 0) == (1, 0) and col(MAPS[2][1], 1) == (1, 1)      # e1 stays, e2 leans right
assert col(MAPS[3][1], 0) == (2, 0) and col(MAPS[3][1], 1) == (0, 1)
assert col(MAPS[4][1], 0) == (1, 0) and col(MAPS[4][1], 1) == (0, 0)
WINDOW = (-1.7, 2.2, -0.5, 2.1)


ALT = ("Five small grids, each with the house dashed and its image shaded: (a) on its side, roof to the left; (b) "
       "on its side, roof to the right; (c) slanted to the right; (d) twice as wide; (e) just a short segment on "
       "the x axis.")


@figure("a1-map-gallery", size=(FULL, 1.55), panels=5, alt=ALT)
def gallery(*panels):
    for c, (words, M) in zip(panels, MAPS, strict=True):
        plane(c, window=WINDOW)
        house(c, before=True)
        house(c, M)
        c.caption = words
