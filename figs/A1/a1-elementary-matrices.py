"""A1, Chapter 3, fig:elementary-matrices. The three kinds of elementary matrices on the grid and a house.

(a) The swap P12 = [[0, 1], [1, 0]]. (b) The scaling D1(2) = [[2, 0], [0, 1]]. (c) The matrix E12(1) = [[1, 1], [0, 1]],
which adds row 2 to row 1. The method: each matrix is made by its row operation on the identity, and the program
checks that the inverse is the elementary matrix of the same kind that undoes the operation. The image of the grid
is the lattice of the columns, drawn in light grey.
"""

from c3kit import house, mul, plane

from mhb.figlib import FULL, figure

I = [[1, 0], [0, 1]]
P12 = [I[1], I[0]]                                   # swap rows 1 and 2
D12 = [[2 * x for x in I[0]], I[1]]                  # times 2 on row 1
E12 = [[a + b for a, b in zip(I[0], I[1], strict=True)], I[1]]      # row 1 plus row 2
assert (P12, D12, E12) == ([[0, 1], [1, 0]], [[2, 0], [0, 1]], [[1, 1], [0, 1]])
assert mul(P12, P12) == I and mul(D12, [[0.5, 0], [0, 1]]) == I and mul(E12, [[1, -1], [0, 1]]) == I
CASES = [(P12, "swap $P_{12}$"), (D12, "scaling $D_1(2)$"), (E12, "shear $E_{12}(1)$")]
WINDOW = (-0.8, 2.4, -0.6, 2.1)


ALT = ("Each panel shows the house dashed and its shaded image on a grid. (a) The house lies on its side, roof to "
       "the right. (b) It is twice as wide. (c) It slants to the right, on a grid of slanted lines.")


@figure("a1-elementary-matrices", size=(FULL, 2.0), panels=3, alt=ALT)
def elementary(*panels):
    for c, (M, words) in zip(panels, CASES, strict=True):
        plane(c, M, window=WINDOW)
        house(c, before=True)
        house(c, M)
        c.caption = words
