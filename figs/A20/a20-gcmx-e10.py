"""The diagrams E_8, E_9 and E_10 (A20, Chapter 1, Section 1.8).

E_n is the tree with the path 1, 3, 4, ..., n and the vertex 2 joined to 4, in the numbering of Bourbaki. The
program checks the determinants 1, 0, -1 with exact integers before it draws.
"""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

ALT = ("Three trees with single edges, one above the other. Each has a path of vertices numbered 1, 3, 4, 5 and so "
       "on, and the vertex 2 above vertex 4. The top tree is E8 with determinant 1, the middle one is E9, which is "
       "E8 with one affine vertex, with determinant 0, and the bottom one is E10 with determinant -1.")


def e_matrix(n):
    a = [[2 if i == j else 0 for j in range(n)] for i in range(n)]
    edges = [(1, 3), (2, 4)] + [(k, k + 1) for k in range(3, n)]
    for i, j in edges:
        a[i - 1][j - 1] = a[j - 1][i - 1] = -1
    return a, edges


def det(a):
    m = [[Fraction(x) for x in row] for row in a]
    n, d = len(m), Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if m[r][c] != 0), None)
        if p is None:
            return Fraction(0)
        if p != c:
            m[c], m[p] = m[p], m[c]
            d = -d
        d *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            for k in range(c, n):
                m[r][k] -= f * m[c][k]
    return d


def place(k):
    return (2.0, 0.75) if k == 2 else ((0.0, 0.0) if k == 1 else (k - 2.0, 0.0))


@figure("a20-gcmx-e10", size=(FULL, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.view(-1.9, 10.6, -0.5, 6.0)
    for row, (n, name) in enumerate([(8, "E_8"), (9, "E_9"), (10, "E_{10}")]):
        a, edges = e_matrix(n)
        assert det(a) == 9 - n
        oy = 4.6 - 2.1 * row
        at = {k: (place(k)[0], place(k)[1] + oy) for k in range(1, n + 1)}
        for i, j in edges:
            c.segment(at[i], at[j], width=0.7)
        for k, p in at.items():
            c.point(p, r=2.3)
            c.label(p, str(k), pos="right" if k == 2 else "below", size="scriptsize", gap=3.0)
        c.label((-0.6, oy), name, pos="left", size="footnotesize")
        c.text((n - 2 + 0.6, oy), f"$\\det = {9 - n}$", pos="right", size="footnotesize")
