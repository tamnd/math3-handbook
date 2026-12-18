"""C3, Chapter 3, fig:luc-schur. Elimination as a chain of Schur complements, on the matrix of order 3 of
sec:luc-schur.

The program computes in exact rational arithmetic the Schur complement S1 of a_11 = 2, the Schur complement S2 of
the leading block of order 2, and the Schur complement of the entry 1 in S1. It checks S1 = [[1, 1], [3, 5]],
S2 = 2 by both routes, and that the pivots 2, 1, 2 multiply to det A = 4."""

from fractions import Fraction as Fr

from _luc import cells
from mhb.figlib import WIDE, figure

A = [[Fr(2), Fr(1), Fr(1)], [Fr(4), Fr(3), Fr(3)], [Fr(8), Fr(7), Fr(9)]]


def schur1(M):
    """The Schur complement of the entry (1, 1)."""
    return [[M[i][j] - M[i][0] * M[0][j] / M[0][0] for j in range(1, len(M))] for i in range(1, len(M))]


S1 = schur1(A)
S2 = schur1(S1)
assert S1 == [[1, 1], [3, 5]] and S2 == [[2]]
A11 = [[A[0][0], A[0][1]], [A[1][0], A[1][1]]]
d = A11[0][0] * A11[1][1] - A11[0][1] * A11[1][0]
w = [(A11[1][1] * A[0][2] - A11[0][1] * A[1][2]) / d, (A11[0][0] * A[1][2] - A11[1][0] * A[0][2]) / d]
assert w == [0, 1] and A[2][2] - A[2][0] * w[0] - A[2][1] * w[1] == 2
det = (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
       + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))
assert det == 4 == A[0][0] * S1[0][0] * S2[0][0]

ALT = ("Three matrices from left to right joined by arrows. The first is A, with rows 2 1 1, 4 3 3 and 8 7 9; its "
       "entry 2 at the top left is the pivot, shaded in the accent colour. The second is S_1 with rows 1 1 and 3 "
       "5, with the pivot 1 shaded. The third is S_2, the single entry 2, shaded. Under the chain is the product "
       "of the pivots, 2 times 1 times 2 = det A = 4.")


def mat(c, M, x0, y0):
    n = len(M)
    cells(c, n, n, lambda i, j: ("accent", 0.55) if i == j == 0 else None, x0=x0, y0=y0,
          values=lambda i, j: str(M[i][j]), size="small")


@figure("c3-luc-schur", size=(WIDE, 1.5), alt=ALT)
def schur(c):
    mat(c, A, 0, 0)
    mat(c, S1, 4.6, 0.5)
    mat(c, S2, 8.2, 1.0)
    c.arrow((3.1, 1.5), (4.3, 1.5), width=0.6)
    c.arrow((6.7, 1.5), (7.9, 1.5), width=0.6)
    c.label((1.46, 3.0), "A", pos="above", gap=3)
    c.label((5.56, 2.5), "S_1", pos="above", gap=3)
    c.label((8.66, 2.0), "S_2", pos="above", gap=3)
    c.label((4.6, -0.2), r"\det A = 2 \cdot 1 \cdot 2 = 4", pos="below", gap=3)
