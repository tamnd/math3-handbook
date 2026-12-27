"""C7, Chapter 6, fig:mpol-birkhoff. A doubly stochastic matrix as a mixture of three permutation matrices.

The program checks the sums of the rows and columns and the mixture with the weights 1/2, 1/3 and 1/6."""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure

A = [[Q(x, 6) for x in r] for r in ((3, 2, 1), (0, 4, 2), (3, 0, 3))]
TERMS = [(Q(1, 2), (0, 1, 2)), (Q(1, 3), (1, 2, 0)), (Q(1, 6), (2, 1, 0))]
assert all(sum(r) == 1 for r in A) and all(sum(k) == 1 for k in zip(*A)) and sum(w for w, _ in TERMS) == 1
assert all(A[i][j] == sum(w for w, p in TERMS if p[i] == j) for i in range(3) for j in range(3))

ALT = ("Four square tables with three rows and three columns in one line. The first table has filled squares whose sides are "
       "proportional to the entries: 1/2, 1/3, 1/6 in the first row, nothing, 2/3, 1/3 in the second row, and 1/2, nothing, 1/2 in "
       "the third row. It is equal to 1/2 times a table with full squares on the diagonal, plus 1/3 times a table with full squares "
       "at 12, 23 and 31, plus 1/6 times a table with full squares at 13, 22 and 31.")


def table(c, x, m):
    for k in range(4):
        c.segment((x, k), (x + 3, k), color="muted", width=0.5)
        c.segment((x + k, 0), (x + k, 3), color="muted", width=0.5)
    for i in range(3):
        for j in range(3):
            h = 0.43 * float(m[i][j])
            if h:
                u, v = x + j + 0.5, 2.5 - i
                c.polygon([(u - h, v - h), (u + h, v - h), (u + h, v + h), (u - h, v + h)], fill="accent", color=None)


@figure("c7-mpol-birkhoff", size=(FULL, 1.15), alt=ALT)
def birkhoff(c):
    c.view(-0.2, 18.5, -0.2, 3.2)
    table(c, 0, A)
    for k, (w, p) in enumerate(TERMS):
        x = 5.0 + 5.15 * k
        sign = "=" if k == 0 else "+"
        c.label((x - 1.0, 1.5), rf"{sign}\;\frac{{{w.numerator}}}{{{w.denominator}}}", pos="center")
        table(c, x, [[int(p[i] == j) for j in range(3)] for i in range(3)])
