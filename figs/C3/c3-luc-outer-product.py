"""C3, Chapter 3, fig:luc-outer-product. Steps 1, 2 and 3 of the outer product form of LU on a matrix of order 6.

At step k the pivot is entry (k, k), the column below it becomes column k of L, the row to its right becomes row
k of U, and the active block of order 6 - k receives an update of rank one. The program checks that the parts
cover the matrix: 1 pivot, 2 (6 - k) entries of L and U, (6 - k)^2 entries in the active block and the rest
final."""

from _luc import cells
from mhb.figlib import FULL, figure

N = 6


def part(k, i, j):
    """The part of entry (i, j), counted from 0, at step k, counted from 1."""
    k -= 1
    if i < k or j < k:
        return "final"
    if i == k and j == k:
        return "pivot"
    if j == k:
        return "L"
    if i == k:
        return "U"
    return "active"


SHADE = {"final": None, "pivot": ("accent", 0.0), "L": ("accent", 0.7), "U": ("accent", 0.7),
         "active": ("muted", 0.6)}
for k in (1, 2, 3):
    parts = [part(k, i, j) for i in range(N) for j in range(N)]
    assert parts.count("pivot") == 1 and parts.count("L") == parts.count("U") == N - k
    assert parts.count("active") == (N - k) ** 2 and parts.count("final") == N * N - (N - k + 1) ** 2

ALT = ("Three grids of 6 by 6 squares, for the steps k = 1, 2 and 3. In each grid the pivot square (k, k) is "
       "filled with the accent colour, the squares below it and to its right are a light tint of the accent, the "
       "block below and to the right is grey, and the first k - 1 rows and columns are white. The white part "
       "grows and the grey block shrinks from step to step.")


@figure("c3-luc-outer-product", size=(FULL, 1.75), panels=3, alt=ALT)
def outer_product(a, b, c):
    for cv, k in zip((a, b, c), (1, 2, 3)):
        cells(cv, N, N, lambda i, j, k=k: SHADE[part(k, i, j)])
        cv.caption = f"k = {k}"
