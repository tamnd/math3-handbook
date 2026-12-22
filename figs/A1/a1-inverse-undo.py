"""A1, Chapter 3, fig:inverse-undo. A matrix and its inverse on the grid.

A = [[2, 1], [1, 1]] has det 1 and inverse [[1, -1], [-1, 2]]. (a) The grid and a house. (b) After A: the image of
the grid is the lattice of the columns (2, 1) and (1, 1). (c) After the inverse: each point is back in its place. The
method: the program checks A times its inverse in both orders in exact fractions, and draws the inverse times the
image of the house and of the grid, which are the house and the grid again.
"""

from c3kit import house, mul, plane

from mhb.figlib import FULL, figure

A = [[2, 1], [1, 1]]
AINV = [[1, -1], [-1, 2]]
assert mul(A, AINV) == [[1, 0], [0, 1]] == mul(AINV, A)
BACK = [[float(x) for x in r] for r in mul(AINV, A)]
WINDOW = (-0.7, 3.4, -0.6, 2.4)


ALT = ("Three grids with a shaded house and its door. (a) The house upright. (b) The house squeezed into a thin "
       "slanted shape on a slanted grid, the house dashed. (c) The house upright again, the slanted shape dashed.")


@figure("a1-inverse-undo", size=(FULL, 1.75), panels=3, alt=ALT)
def inverse_undo(a, b, c):
    plane(a, window=WINDOW)
    house(a)
    a.caption = "before"
    plane(b, A, window=WINDOW)
    house(b, before=True)
    house(b, A)
    b.caption = "after $A$"
    plane(c, BACK, window=WINDOW)
    house(c, A, before=True)
    house(c, BACK)
    c.caption = "after $A^{-1}$"
