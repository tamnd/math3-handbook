"""A2, Chapter 11, fig:tp-opening. The basis tensors of F^3 (x) F^3, and the coefficients of one pure tensor.

(a) The nine basis tensors e_i (x) f_j in a 3 by 3 table: row i belongs to e_i, column j to f_j. (b) The pure tensor
v (x) w with v = (1, 2, -1) and w = (2, 0, 3): the cell (i, j) holds v_i w_j. The method: the program computes the
table as an outer product, checks that its rank is 1 (each row is a multiple of w), and tints the cells by size.
"""

from tpkit import by_size, outer, rank, table

from mhb.figlib import FULL, figure

V, W = (1, 2, -1), (2, 0, 3)
T = outer(V, W)
assert rank(T) == 1 and T[1] == [2 * x for x in T[0]] and T[2] == [-x for x in T[0]]

ALT = ("Two tables of three rows and three columns. In the first, the cell in row i and column j holds the basis "
       "tensor e_i tensor f_j. In the second, the rows are labelled by the entries 1, 2, -1 of v and the columns by "
       "the entries 2, 0, 3 of w, and each cell holds the product: 2 0 3, 4 0 6, -2 0 -3.")


@figure("a2-tp-opening", size=(FULL, 1.9), panels=2, alt=ALT)
def opening(a, b):
    names = [[rf"e_{i + 1} \otimes f_{j + 1}" for j in range(3)] for i in range(3)]
    table(a, [[""] * 3 for _ in range(3)], 0, 0, cell=1.25, text=False)
    for i in range(3):
        a.label((-0.3, -1.25 * i - 0.625), f"e_{i + 1}", pos="left", color="muted")
        a.label((1.25 * i + 0.625, 0.2), f"f_{i + 1}", pos="above", color="muted")
        for j in range(3):
            a.label((1.25 * j + 0.625, -1.25 * i - 0.625), names[i][j], pos="center", size="footnotesize")
    a.caption = r"the basis $e_i \otimes f_j$"
    table(b, T, 0, 0, cell=1.25, fill=by_size(6))
    for i in range(3):
        b.label((-0.3, -1.25 * i - 0.625), str(V[i]), pos="left", color="accent")
        b.label((1.25 * i + 0.625, 0.2), str(W[i]), pos="above", color="accent")
    b.label((-1.15, -1.875), "v", pos="center", color="muted")
    b.label((1.875, 0.95), "w", pos="center", color="muted")
    b.caption = r"$v \otimes w$, with entries $v_i w_j$"
