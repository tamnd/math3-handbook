"""T2, Chapter 6, fig:fcls-relations. Four elements of Z[sqrt(-30)], their exponent rows, and the Smith diagonal.

The program finds the exponents of p2, p3, p5 in each element. A prime p | 30 is ramified and p_p holds x + y s exactly
when p | x. The Smith diagonal comes from the greatest common divisors of the minors.
"""

import itertools
import math

from mhb.figlib import FULL, figure

P = (2, 3, 5)
ELEMENTS = (("2", (2, 0)), ("3", (3, 0)), ("5", (5, 0)), (r"\sqrt{-30}", (0, 1)))


def norm(x, y):
    return x * x + 30 * y * y


def row(x, y):
    """One prime of norm p lies over each p, so the exponent is that of p in the norm."""
    n, out = norm(x, y), []
    for p in P:
        e = 0
        while n % p == 0:
            n, e = n // p, e + 1
        out.append(e)
    assert n == 1
    return out


A = [row(*x) for _, x in ELEMENTS]
assert A == [[2, 0, 0], [0, 2, 0], [0, 0, 2], [1, 1, 1]]


def det(M):
    if len(M) == 1:
        return M[0][0]
    return sum((-1) ** j * M[0][j] * det([r[:j] + r[j + 1:] for r in M[1:]]) for j in range(len(M)))


G = [1]
for k in (1, 2, 3):
    G.append(math.gcd(*(det([[A[i][j] for j in J] for i in I]) for I in itertools.combinations(range(4), k)
                        for J in itertools.combinations(range(3), k))))
DIAG = [G[k] // G[k - 1] for k in (1, 2, 3)]
assert DIAG == [1, 2, 2]

ALT = ("Left, the elements 2, 3, 5 and the square root of -30. Arrows lead to the rows 2 0 0, 0 2 0, 0 0 2 and 1 1 1 of "
       "a table with the columns p2, p3, p5. An arrow marked Smith leads to a table with the diagonal 1, 2, 2. Arrows "
       "lead from its entries to a trivial group and to two groups Z/2.")


@figure("t2-fcls-relations", size=(FULL * 0.9, 1.75), alt=ALT)
def plot(c):
    def grid(x0, rows, shade):
        c.region([(x0, 0), (x0 + 3, 0), (x0 + 3, 4), (x0, 4)], color="accent", k=0.92)
        for i, r in enumerate(rows):
            for j, v in enumerate(r):
                if shade(i, j):
                    c.region([(x0 + j, 3 - i), (x0 + j + 1, 3 - i), (x0 + j + 1, 4 - i), (x0 + j, 4 - i)], color="accent",
                             k=0.7)
                c.label((x0 + j + 0.5, 3.5 - i), str(v), pos="center", size="footnotesize",
                        color="ink" if v else "muted")
        for k in range(5):
            c.segment((x0, k), (x0 + 3, k), color="muted", width=0.4)
        for k in range(4):
            c.segment((x0 + k, 0), (x0 + k, 4), color="muted", width=0.4)

    grid(0, A, lambda i, j: A[i][j] != 0)
    for i, (name, _) in enumerate(ELEMENTS):
        c.arrow((-1.3, 3.5 - i), (-0.2, 3.5 - i), color="ink", width=0.6)
        c.label((-1.35, 3.5 - i), name, pos="left", size="footnotesize")
    for j, p in enumerate(P):
        c.label((j + 0.5, 4), rf"\mathfrak{{p}}_{p}", pos="above", size="footnotesize")
    c.arrow((3.35, 2), (5.65, 2), color="ink")
    c.text((4.5, 2), "Smith", pos="above", size="footnotesize")
    grid(6, [[DIAG[i] if i == j else 0 for j in range(3)] for i in range(4)], lambda i, j: i == j)
    for i in range(3):
        c.arrow((9.2, 3.5 - i), (10.3, 3.5 - i), color="ink", width=0.6)
        if DIAG[i] == 1:
            c.text((10.35, 3.5 - i), "trivial", pos="right", size="footnotesize")
        else:
            c.label((10.35, 3.5 - i), rf"\mathbb{{Z}}/{DIAG[i]}", pos="right", size="footnotesize")
