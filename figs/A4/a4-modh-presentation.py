"""A4, Chapter 8, fig:modh-presentation. From the matrix A = [[2, 1], [0, 3]] to the module Z^2 / A Z^2 = Z/6.

The program runs alg:modh-quotient-order on A, the column steps of examples/A4/zmodule: it gets the echelon form
H = [[1, 0], [3, 6]] with pivots 1 and 6, so the order is 6 = det A. It then reduces each point of a box of Z^2 by H
and checks that the normal forms are the six vectors (0, j), j = 0, ..., 5, and that (5, 7) reduces to (0, 4).
"""

from mhb.figlib import FULL, figure

A = [[2, 1], [0, 3]]


def hermite(a):
    h = [row[:] for row in a]
    n, k = len(h), len(h[0])
    c, piv = 0, []
    for i in range(n):
        if c >= k:
            break
        for j in range(c + 1, k):
            while h[i][j] != 0:
                q = h[i][c] // h[i][j]
                for r in range(n):
                    h[r][c] -= q * h[r][j]
                for r in range(n):
                    h[r][c], h[r][j] = h[r][j], h[r][c]
        if h[i][c] != 0:
            if h[i][c] < 0:
                for r in range(n):
                    h[r][c] = -h[r][c]
            piv.append(i)
            c += 1
    return h, piv


def reduce(h, piv, b):
    b = b[:]
    for col, i in enumerate(piv):
        q = b[i] // h[i][col]
        for r in range(len(b)):
            b[r] -= q * h[r][col]
    return tuple(b)


H, PIV = hermite(A)
assert H == [[1, 0], [3, 6]] and PIV == [0, 1]
assert H[0][0] * H[1][1] == A[0][0] * A[1][1] - A[0][1] * A[1][0] == 6
FORMS = {reduce(H, PIV, [a, b]) for a in range(-6, 7) for b in range(-6, 7)}
assert FORMS == {(0, j) for j in range(6)}
assert reduce(H, PIV, [5, 7]) == (0, 4)

ALT = ("Three stages from left to right, joined by arrows. Left: the matrix A with rows 2, 1 and 0, 3. Middle: the "
       "matrix H with rows 1, 0 and 3, 6, with the pivots 1 and 6 shaded. Right: a column of six dots labelled (0, 0) "
       "to (0, 5), the representatives of the six elements of Z^2 / A Z^2.")

S = 0.45


def matrix(c, m, x0, y0, name, shade=()):
    for i in range(2):
        for j in range(2):
            x, y = x0 + j * S, y0 - (i + 1) * S
            if (i, j) in shade:
                c.region([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color="accent")
            c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4)
            c.label((x + S / 2, y + S / 2), str(m[i][j]), pos="center", size="footnotesize", gap=0)
    c.label((x0 + S, y0 + 0.08), name, pos="above", size="footnotesize")


@figure("a4-modh-presentation", size=(FULL * 0.85, 1.7), alt=ALT)
def presentation(c):
    matrix(c, A, 0.0, 0.45, "A")
    c.arrow((1.05, 0.0), (1.75, 0.0), color="muted", width=0.6)
    matrix(c, H, 1.9, 0.45, "H", shade=[(0, 0), (1, 1)])
    c.arrow((2.95, 0.0), (3.65, 0.0), color="muted", width=0.6)
    for j in range(6):
        y = 0.75 - j * 0.3
        c.point((3.9, y), color="accent", r=2.0)
        c.label((3.9, y), f"(0, {j})", pos="right", size="scriptsize", gap=3)
    c.label((4.15, 0.83), r"\mathbb{Z}^2 / A\mathbb{Z}^2", pos="above", size="footnotesize")
