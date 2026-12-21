"""A8, Chapter 4, fig:ctab-dixon. A class matrix of S_4, its eigenvalues, and the rows of the table it gives.

The program lists S_4 and its classes in the order 1, (1 2), (1 2)(3 4), (1 2 3), (1 2 3 4), and computes the
class algebra constants a_tjk = #{(x, y) : x a transposition, y in C_j, xy = g_k}. The class matrix M with
M[j][k] = a_tjk has the eigenvalues 6, -6, 0, 2, -2, all distinct. For each eigenvalue the program finds the
eigenvector w with w_1 = 1 by exact elimination, checks that w_k = |C_k| chi(g_k)/chi(1) for a row chi of the table,
and recovers chi(1) from chi(1)^2 = 24 / sum_k w_k w_k / |C_k| (all classes of S_4 are their own inverses).
"""

import itertools
from fractions import Fraction

from mhb.figlib import FULL, figure, tint

PERMS = list(itertools.permutations(range(4)))


def mul(p, q):
    return tuple(p[q[i]] for i in range(4))


def cycle_type(p):
    seen, t = set(), []
    for i in range(4):
        n, j = 0, i
        while j not in seen:
            seen.add(j)
            j, n = p[j], n + 1
        if n:
            t.append(n)
    return tuple(sorted(t, reverse=True))


TYPES = [(1, 1, 1, 1), (2, 1, 1), (2, 2), (3, 1), (4,)]
CL = [[p for p in PERMS if cycle_type(p) == t] for t in TYPES]
SIZES = [len(x) for x in CL]
M = [[sum(1 for x in CL[1] for y in CL[j] if mul(x, y) == CL[k][0]) for k in range(5)] for j in range(5)]
assert M == [[0, 1, 0, 0, 0], [6, 0, 2, 3, 0], [0, 1, 0, 0, 2], [0, 4, 0, 0, 4], [0, 0, 4, 3, 0]]
TABLE = [[1, 1, 1, 1, 1], [1, -1, 1, 1, -1], [2, 0, 2, -1, 0], [3, 1, -1, 0, -1], [3, -1, -1, 0, 1]]


def eigvec(lam):
    """The vector w with w[0] = 1 and M w = lam w, by elimination over Q; the space must be a line."""
    A = [[Fraction(M[j][k] - (lam if j == k else 0)) for k in range(5)] for j in range(5)]
    piv, r = [], 0
    for col in range(5):
        k = next((i for i in range(r, 5) if A[i][col] != 0), None)
        if k is None:
            continue
        A[r], A[k] = A[k], A[r]
        A[r] = [x / A[r][col] for x in A[r]]
        for i in range(5):
            if i != r and A[i][col] != 0:
                A[i] = [x - A[i][col] * y for x, y in zip(A[i], A[r])]
        piv.append(col)
        r += 1
    free = [col for col in range(5) if col not in piv]
    assert len(free) == 1
    w = [Fraction(0)] * 5
    w[free[0]] = Fraction(1)
    for i, col in enumerate(piv):
        w[col] = -A[i][free[0]]
    return [x / w[0] for x in w]


LAMS = [6, -6, 0, 2, -2]
ROWS = []
for lam, chi in zip(LAMS, TABLE):
    assert lam == Fraction(SIZES[1] * chi[1], chi[0])
    w = eigvec(lam)
    assert w == [Fraction(s * x, chi[0]) for s, x in zip(SIZES, chi)]
    d2 = Fraction(24) / sum(x * x / s for x, s in zip(w, SIZES))
    assert d2 == chi[0] ** 2
    assert [chi[0] * x / s for x, s in zip(w, SIZES)] == chi
    ROWS.append((lam, w, chi))

ALT = ("Left: the five by five class matrix M of the transpositions of S 4, with rows 0, 1, 0, 0, 0; 6, 0, 2, 3, 0; "
       "0, 1, 0, 0, 2; 0, 4, 0, 0, 4; 0, 0, 4, 3, 0. An arrow leads to a table with one row for each eigenvalue: "
       "eigenvalue 6, eigenvector 1, 6, 3, 8, 6, character 1, 1, 1, 1, 1; eigenvalue minus 6, eigenvector 1, minus "
       "6, 3, 8, minus 6, character sgn; eigenvalue 0, eigenvector 1, 0, 3, minus 4, 0, character 2, 0, 2, minus 1, "
       "0; eigenvalue 2, eigenvector 1, 2, minus 1, 0, minus 2, character 3, 1, minus 1, 0, minus 1; eigenvalue "
       "minus 2, eigenvector 1, minus 2, minus 1, 0, 2, character 3, minus 1, minus 1, 0, 1.")


def vec(v):
    return r"(" + r",\ ".join(str(x) for x in v) + ")"


@figure("a8-ctab-dixon", size=(FULL, 2.2), alt=ALT)
def dixon(c):
    gx, gy = 0.42, 0.36
    x0m, y0m = 0.9, 2 * gy
    for j, row in enumerate(M):
        for k, v in enumerate(row):
            c.label((x0m + gx * k, y0m - gy * j), str(v), pos="center", size="footnotesize")
    lo, hi = y0m - 4 * gy - 0.22, y0m + 0.22
    left, right = x0m - 0.28, x0m + 4 * gx + 0.28
    c.polyline([(left + 0.1, hi), (left, hi), (left, lo), (left + 0.1, lo)], color="ink", width=0.6)
    c.polyline([(right - 0.1, hi), (right, hi), (right, lo), (right - 0.1, lo)], color="ink", width=0.6)
    c.label((left - 0.1, 0.0), "M =", pos="left", size="footnotesize")
    c.arrow((3.0, 0.0), (3.7, 0.0), color="accent", width=0.8)
    x0, rh, top = 4.0, 0.42, 1.1
    xs = [x0 + 0.45, x0 + 2.7, x0 + 6.4]
    for x, h in zip(xs, ["eigenvalue", "eigenvector " + r"$w$", "row " + r"$\chi = \chi(1)\,w_k/|C_k|$"]):
        c.text((x, top), h, pos="center", size="scriptsize", color="muted")
    c.segment((x0 - 0.1, top - 0.22), (x0 + 8.0, top - 0.22), color="muted", width=0.4)
    for i, (lam, w, chi) in enumerate(ROWS):
        y = top - 0.22 - rh * (i + 0.55)
        c.label((xs[0], y), str(lam), pos="center", size="footnotesize", color="accent")
        c.label((xs[1], y), vec(w), pos="center", size="footnotesize")
        c.label((xs[2], y), vec(chi), pos="center", size="footnotesize")
