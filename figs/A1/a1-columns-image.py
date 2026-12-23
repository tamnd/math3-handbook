"""A1, Chapter 3, fig:columns-image. The columns of A are the images of e1 and e2.

A = [[3, 1], [1, 2]] and x = (1, 2). (a) x = e1 + 2 e2 on the square grid. (b) A x = a1 + 2 a2 = (5, 5) on the grid
that the columns a1 = (3, 1) and a2 = (1, 2) span. The method: the program computes A x by rows and as the
combination of the columns, and checks that the two agree.
"""

from mhb.figlib import FULL, figure, style
from mhb.figlib.linalg import combination, lattice

A = [[3, 1], [1, 2]]
X = (1, 2)
by_rows = tuple(sum(A[i][k] * X[k] for k in range(2)) for i in range(2))
by_columns = tuple(X[0] * A[i][0] + X[1] * A[i][1] for i in range(2))
assert by_rows == by_columns == (5, 5)


ALT = ("(a) Square grid: arrows e1, e2 and x from the origin 0, x reaching (1, 2), a dashed line from the tip of e1 "
       "up to it. (b) Slanted grid: arrows a1, a2 and a long arrow to Ax = (5, 5), a dashed line from the tip of a1 "
       "parallel to a2.")


@figure("a1-columns-image", size=(FULL, 2.5), panels=2, ratios=(1, 1.6), alt=ALT)
def columns_image(a, b):
    a.view(-0.6, 2.6, -0.6, 3.4)
    combination(a, (1, 0), (0, 1), *X, grid=(-1, 3, -1, 4), labels=(r"\mathbf{e}_1", r"\mathbf{e}_2"),
                name=r"\mathbf{x}")
    a.caption = r"$\mathbf{x} = \mathbf{e}_1 + 2\mathbf{e}_2$"
    b.view(-0.6, 6.2, -0.6, 5.8)
    a1, a2 = (A[0][0], A[1][0]), (A[0][1], A[1][1])
    lattice(b, a1, a2, -1, 3, -1, 4)
    b.helper(a1, by_columns)
    b.arrow((0, 0), a1, label=r"\mathbf{a}_1", pos="below right", at=0.6)
    b.arrow((0, 0), a2, label=r"\mathbf{a}_2", pos="left", at=0.6)
    b.arrow((0, 0), by_columns, color="accent", width=style.CURVE)
    b.label(by_columns, r"A\mathbf{x} = (5, 5)", pos="left", color="accent", gap=3.5, halo=True)  # on the grid
    b.point((0, 0), "0", pos="below left")
    b.caption = r"$A\mathbf{x} = \mathbf{a}_1 + 2\mathbf{a}_2$"
