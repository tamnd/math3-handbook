"""A20, Chapter 1, fig:gcmx-untwisted. The untwisted affine diagrams with the marks, the entries of the vector delta with
A delta = 0. The program builds each matrix in the numbering of the chapter (the families for one value of l, with a
dashed edge for the part that repeats), draws the edges from the entries by the rule of def:gcmx-diagram, and computes
the kernel exactly. Checked: each matrix has a kernel of dimension 1, spanned by the marks of the table of the chapter,
and each proper principal submatrix on vertices 1, ..., l has a positive determinant."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from fractions import Fraction  # noqa: E402
from math import dist  # noqa: E402


def gcm(n, edges):
    """The matrix with 2 on the diagonal and the entries a_ij, a_ji of each edge (i, j, a_ij, a_ji)."""
    a = [[2 if i == j else 0 for j in range(n)] for i in range(n)]
    for i, j, x, y in edges:
        a[i][j], a[j][i] = x, y
    return a


def chain(n, start=0):
    return [(i, i + 1, -1, -1) for i in range(start, n - 1)]


def kernel(a):
    """The kernel of a, computed exactly; returns (dimension, primitive positive vector or None)."""
    n = len(a)
    m = [[Fraction(x) for x in row] for row in a]
    piv, r = [], 0
    for c in range(n):
        p = next((i for i in range(r, n) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        m[r] = [x / m[r][c] for x in m[r]]
        for i in range(n):
            if i != r and m[i][c] != 0:
                m[i] = [x - m[i][c] * y for x, y in zip(m[i], m[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(n) if c not in piv]
    if len(free) != 1:
        return len(free), None
    v = [Fraction(0)] * n
    v[free[0]] = Fraction(1)
    for i, c in enumerate(piv):
        v[c] = -m[i][free[0]]
    den = 1
    for x in v:
        den = den * x.denominator // __import__("math").gcd(den, x.denominator)
    w = [int(x * den) for x in v]
    g = 0
    for x in w:
        g = __import__("math").gcd(g, x)
    w = [x // g for x in w]
    return 1, (w if w[0] > 0 else [-x for x in w])


def det(a):
    n = len(a)
    m = [[Fraction(x) for x in row] for row in a]
    d = Fraction(1)
    for c in range(n):
        p = next((i for i in range(c, n) if m[i][c] != 0), None)
        if p is None:
            return Fraction(0)
        if p != c:
            m[c], m[p] = m[p], m[c]
            d = -d
        d *= m[c][c]
        for i in range(c + 1, n):
            f = m[i][c] / m[c][c]
            m[i] = [x - f * y for x, y in zip(m[i], m[c])]
    return d


def h(xs, y=0.0):
    return [(x, y) for x in xs]


# name, matrix, positions of the vertices 0, 1, ..., dashed edges, marks of the table
DIAGRAMS = [
    ("A_1^{(1)}", gcm(2, [(0, 1, -2, -2)]), h([0, 1.6]), [], [1, 1]),
    ("A_\\ell^{(1)}", gcm(6, chain(6, 1) + [(0, 1, -1, -1), (0, 5, -1, -1)]),
     [(2, 1.0)] + h([0, 1, 2, 3, 4]), [(2, 3)], [1] * 6),
    ("B_\\ell^{(1)}", gcm(6, [(0, 2, -1, -1), (1, 2, -1, -1)] + chain(5, 2) + [(4, 5, -1, -2)]),
     [(0, 0.4), (0, -0.4), (0.8, 0), (1.8, 0), (2.8, 0), (3.8, 0)], [(3, 4)], [1, 1, 2, 2, 2, 2]),
    ("C_\\ell^{(1)}", gcm(5, [(0, 1, -1, -2)] + chain(4, 1) + [(3, 4, -2, -1)]), h([0, 1, 2, 3, 4]), [(2, 3)],
     [1, 2, 2, 2, 1]),
    ("D_\\ell^{(1)}", gcm(7, [(0, 2, -1, -1), (1, 2, -1, -1), (2, 3, -1, -1), (3, 4, -1, -1), (4, 5, -1, -1),
                            (4, 6, -1, -1)]),
     [(0, 0.4), (0, -0.4), (0.8, 0), (1.8, 0), (2.8, 0), (3.6, 0.4), (3.6, -0.4)], [(2, 3)], [1, 1, 2, 2, 2, 1, 1]),
    ("G_2^{(1)}", gcm(3, [(0, 2, -1, -1), (1, 2, -3, -1)]), [(0, 0), (2, 0), (1, 0)], [], [1, 3, 2]),
    ("F_4^{(1)}", gcm(5, [(0, 1, -1, -1), (1, 2, -1, -1), (2, 3, -1, -2), (3, 4, -1, -1)]),
     h([0, 1, 2, 3, 4]), [], [1, 2, 3, 4, 2]),
    ("E_6^{(1)}", gcm(7, [(1, 3, -1, -1), (3, 4, -1, -1), (4, 5, -1, -1), (5, 6, -1, -1), (2, 4, -1, -1),
                        (0, 2, -1, -1)]),
     [(2, 1.3), (0, 0), (2, 0.65), (1, 0), (2, 0), (3, 0), (4, 0)], [], [1, 1, 2, 2, 3, 2, 1]),
    ("E_7^{(1)}", gcm(8, [(0, 1, -1, -1), (1, 3, -1, -1), (3, 4, -1, -1), (4, 5, -1, -1), (5, 6, -1, -1),
                        (6, 7, -1, -1), (2, 4, -1, -1)]),
     [(0, 0), (1, 0), (3, 0.65), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0)], [], [1, 2, 2, 3, 4, 3, 2, 1]),
    ("E_8^{(1)}", gcm(9, [(1, 3, -1, -1), (3, 4, -1, -1), (4, 5, -1, -1), (5, 6, -1, -1), (6, 7, -1, -1),
                        (7, 8, -1, -1), (2, 4, -1, -1), (0, 8, -1, -1)]),
     [(7, 0), (0, 0), (2, 0.65), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0)], [], [1, 2, 3, 4, 6, 5, 4, 3, 2]),
]
for name, a, pos, dashed, marks in DIAGRAMS:
    k, v = kernel(a)
    assert k == 1 and v == marks, (name, v)
    assert len(pos) == len(a)
    assert det([row[1:] for row in a[1:]]) > 0                     # vertices 1, ..., l: finite type
    assert all(x > 0 for x in v)

ALT = ("Ten affine diagrams in two columns, each with its mark next to each vertex, the vertex 0 drawn "
       "hollow. Left column: A_1^(1), two vertices with a double line and arrows at both ends; A_l^(1), a cycle "
       "with all marks 1; B_l^(1), a fork at the left and a double line with the arrow at the right end, marks 1, 1 "
       "and then 2; C_l^(1), a path with double lines at both ends whose arrows point inward, marks 1, 2, ..., 2, 1; "
       "D_l^(1), forks at both ends, marks 1 at the four end vertices and 2 inside. Right column: G_2^(1) with marks "
       "1, 2, 3 along the path; F_4^(1) with marks 1, 2, 3, 4, 2; E_6^(1), E_7^(1) and E_8^(1), with the largest marks "
       "3, 4 and 6 at the branch vertex.")


def link(c, p, q, lines, arrow_p=False, arrow_q=False, dash="solid", gap=0.09, width=0.7):
    """lines parallel lines from p to q, with arrow heads in the middle that point to p or to q."""
    d = dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    for k in range(lines):
        t = (k - (lines - 1) / 2) * gap
        c.segment((p[0] - t * u[1], p[1] + t * u[0]), (q[0] - t * u[1], q[1] + t * u[0]), width=width, dash=dash)
    s = max(lines - 1, 1) * gap / 2 + 0.06
    off = 0.3 if arrow_p and arrow_q else 0.12
    for sign in (1, -1):
        if (arrow_q if sign == 1 else arrow_p):
            m = ((p[0] + q[0]) / 2 + sign * off * u[0], (p[1] + q[1]) / 2 + sign * off * u[1])
            for side in (1, -1):
                back = (m[0] - sign * 0.14 * u[0] - side * s * u[1], m[1] - sign * 0.14 * u[1] + side * s * u[0])
                c.segment(m, back, width=width)


def draw_diagram(c, origin, name, a, pos, dashed, marks):
    ox, oy = origin
    at = [(ox + x, oy + y) for x, y in pos]
    n = len(a)
    for i in range(n):
        for j in range(i + 1, n):
            if a[i][j] == 0:
                continue
            x, y = -a[i][j], -a[j][i]
            if (i, j) in dashed:
                link(c, at[i], at[j], 1, dash="dashed")
            elif x * y <= 4:
                lines = max(x, y)
                link(c, at[j], at[i], lines, arrow_q=x > 1, arrow_p=y > 1)
    for k, p in enumerate(at):
        c.point(p, r=2.3, hollow=k == 0)
        nb = [q for m, q in enumerate(at) if a[k][m] != 0 and m != k and abs(q[0] - p[0]) < 1e-9]
        under, over = any(q[1] > p[1] for q in nb), any(q[1] < p[1] for q in nb)
        side = "right" if over else ("below" if under or pos[k][1] < 0 else "above")
        nx = [q[0] - p[0] for m, q in enumerate(at) if a[k][m] != 0 and m != k]
        if not nb and pos[k][1] != 0 and nx and all(t > 0 for t in nx):
            side = "left"
        elif not nb and pos[k][1] != 0 and nx and all(t < 0 for t in nx):
            side = "right"
        most = max(max(-a[i][m], -a[m][i]) for i in range(n) for m in range(n) if m != i and (i, m) not in dashed)
        most = max(most, 1)
        extra = 0 if side == "right" else 1.3 * (most - 1)
        c.label(p, str(marks[k]), pos=side, size="scriptsize", gap=3.2 + extra)
    c.label((ox - 0.55, oy), name, pos="left", size="footnotesize")


LAYOUT = [(1.4, 6.6), (1.4, 4.9), (1.4, 3.3), (1.4, 1.7), (1.4, 0.1), (8.6, 6.6), (8.6, 5.2), (8.6, 3.0),
          (8.6, 1.5), (8.6, 0.0)]


@figure("a20-gcmx-untwisted", size=(FULL, 2.45), alt=ALT)
def draw(c):
    c.view(-1.3, 16.4, -0.8, 7.3)
    for origin, d in zip(LAYOUT, DIAGRAMS):
        draw_diagram(c, origin, *d)
