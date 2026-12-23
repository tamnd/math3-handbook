"""A1, Chapter 3, fig:product-four-ways. One product seen in four ways.

A = [[1, 2], [3, 4]], B = [[2, 0], [1, 3]] and AB = [[4, 6], [10, 12]]. (a) The entry (1, 1) is row 1 of A times
column 1 of B. (b) Column 2 of AB is A times column 2 of B. (c) Row 2 of AB is row 2 of A times B. (d) AB is the sum
of the outer products of the columns of A with the rows of B. The method: the program computes the product in each
of the four ways in exact arithmetic and checks that all four give the same matrix; the tinted cells are the numbers
that each view uses.
"""

from c3kit import cells, mul

from mhb.figlib import FULL, figure

A = [[1, 2], [3, 4]]
B = [[2, 0], [1, 3]]
AB = mul(A, B)
assert AB == [[4, 6], [10, 12]]
by_entries = [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
by_columns = [[sum(A[i][k] * B[k][j] for k in range(2)) for i in range(2)] for j in range(2)]     # A b_j
by_rows = [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]        # a_i B
OUTER = [[[A[i][k] * B[k][j] for j in range(2)] for i in range(2)] for k in range(2)]           # a_k b_k^T
assert by_entries == AB and [list(c) for c in zip(*by_columns, strict=True)] == AB and by_rows == AB
assert [[OUTER[0][i][j] + OUTER[1][i][j] for j in range(2)] for i in range(2)] == AB
assert OUTER == [[[2, 0], [6, 0]], [[2, 6], [4, 12]]]

ROW = {(0, 0), (0, 1)}
COL = {(0, 0), (1, 0)}
VIEWS = [
    ("by entries", ROW, COL, {(0, 0)}),
    ("by columns", set(), {(0, 1), (1, 1)}, {(0, 1), (1, 1)}),
    ("by rows", {(1, 0), (1, 1)}, set(), {(1, 0), (1, 1)}),
]


def product_line(c, ta, tb, tab):
    """A B = AB with tinted cells, on one line."""
    cells(c, A, at=(0, 0), tinted=ta, name="A")
    cells(c, B, at=(2.7, 0), tinted=tb, name="B")
    c.label((5.2, -1), "=", pos="center")
    cells(c, AB, at=(5.7, 0), strong=tab, name="AB")


ALT = ("Each panel shows A, rows 1 2 and 3 4, times B, rows 2 0 and 1 3, with tinted cells. (a) Row 1 of A, column "
       "1 of B, and 4 in AB, rows 4 6 and 10 12. (b) Column 2 of B and of AB. (c) Row 2 of A and of AB. (d) Column "
       "1 of A and row 1 of B give the tinted 2 0, 6 0, plus 2 6, 4 12.")


@figure("a1-product-four-ways", size=(FULL, 2.9), panels=4, cols=2, alt=ALT)
def four_ways(*panels):
    for c, (words, ta, tb, tab) in zip(panels[:3], VIEWS, strict=True):
        product_line(c, ta, tb, tab)
        c.caption = words
    d = panels[3]
    cells(d, A, at=(0, 0), tinted=COL, name="A")
    cells(d, B, at=(2.7, 0), tinted=ROW, name="B")
    d.label((5.2, -1), "=", pos="center")
    cells(d, OUTER[0], at=(5.7, 0), strong={(i, j) for i in range(2) for j in range(2)})
    d.label((8.2, -1), "+", pos="center")
    cells(d, OUTER[1], at=(8.7, 0))
    d.caption = "by outer products"
