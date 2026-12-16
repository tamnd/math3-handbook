"""C1, Chapter 7, fig:dls-arrow. The fill-in of the arrow matrix in two orderings.

The matrix of order 8 has 8 on the diagonal, and 1 in its first row and first column. Elimination without pivoting
(it is strictly diagonally dominant) fills the whole matrix. Reversing the order of the rows and columns moves the
dense row and column to the end, and then no entry fills. The program factors both with the Python copy of Factor
and checks the counts: 42 fill entries in L + U for the first order (all the zeros of the matrix) and 0 for the
second."""

from _dls import factor, grid
from mhb.figlib import WIDE, figure

N = 8
A = [[8.0 if i == j else (1.0 if i == 0 or j == 0 else 0.0) for j in range(N)] for i in range(N)]
R = [[A[N - 1 - i][N - 1 - j] for j in range(N)] for i in range(N)]


def pattern(M):
    a, p = factor(M, pivot=False)
    assert p == list(range(N))
    pat = [[0 if a[i][j] == 0 else (1 if M[i][j] != 0 else 2) for j in range(N)] for i in range(N)]
    fill = sum(v == 2 for row in pat for v in row)
    return pat, fill


PA, FA = pattern(A)
PR, FR = pattern(R)
assert FA == N * N - (3 * N - 2) and FR == 0, (FA, FR)

ALT = ("Two 8 by 8 grids of squares. In panel (a) the first row, the first column and the diagonal are black, and "
       "every other square is in the accent colour, so the factors are full. In panel (b) the last row, the last "
       "column and the diagonal are black and all the other squares are empty: no fill-in.")


@figure("c1-dls-arrow", size=(WIDE * 0.8, 1.7), panels=2, alt=ALT)
def arrow(a, b):
    grid(a, PA)
    a.caption = f"dense row first: {FA} fill entries"
    grid(b, PR)
    b.caption = "dense row last: no fill"
