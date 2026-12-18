"""A6, Chapter 4, fig:pidm-opening. The six moves that take diag(2, 4, 6) to diag(2, 2, 12).

The moves are those of ex:pidm-diag-246: C2 + C3, R3 - R2, R2 <-> R3, R3 - 2 R2, C3 - 3 C2, -R3. The program applies
them one by one, checks the frames of the example, checks that the gcd of the 2 by 2 minors is 4 in every frame and
that the determinant is 48 or -48, and checks P A Q = diag(2, 2, 12) with the P and Q of the example.
"""

from itertools import combinations
from math import gcd

from mhb.figlib import FULL, figure


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))


def col_add(m, j, i, q):
    return [[r[k] + q * r[i] if k == j else r[k] for k in range(3)] for r in m]


def row_add(m, j, i, q):
    return [[m[j][k] + q * m[i][k] for k in range(3)] if r == j else list(m[r]) for r in range(3)]


def row_swap(m, i, j):
    m = [list(r) for r in m]
    m[i], m[j] = m[j], m[i]
    return m


def diag(*d):
    return [[d[i] if i == j else 0 for j in range(len(d))] for i in range(len(d))]


A = diag(2, 4, 6)
F = [A]
F.append(col_add(F[-1], 1, 2, 1))
F.append(row_add(F[-1], 2, 1, -1))
F.append(row_swap(F[-1], 1, 2))
F.append(row_add(F[-1], 2, 1, -2))
F.append(col_add(F[-1], 2, 1, -3))
F.append([F[-1][0], F[-1][1], [-x for x in F[-1][2]]])
assert F[1] == [[2, 0, 0], [0, 4, 0], [0, 6, 6]]
assert F[3] == [[2, 0, 0], [0, 2, 6], [0, 4, 0]]
assert F[4] == [[2, 0, 0], [0, 2, 6], [0, 0, -12]]
assert F[6] == diag(2, 2, 12)


def minors2(m):
    return [det([[m[r][c] for c in cs] for r in rs]) for rs in combinations(range(3), 2) for cs in combinations(range(3), 2)]


assert sorted(set(abs(x) for x in minors2(A)) - {0}) == [8, 12, 24]
for m in F:
    g = 0
    for x in minors2(m):
        g = gcd(g, x)
    assert g == 4 and abs(det(m)) == 48
P = [[1, 0, 0], [0, -1, 1], [0, -3, 2]]
Q = [[1, 0, 0], [0, 1, -3], [0, 1, -2]]
assert matmul(matmul(P, A), Q) == diag(2, 2, 12) and abs(det(P)) == 1 == abs(det(Q))

OPS = [r"C_2 + C_3", r"R_3 - R_2", r"R_2 \leftrightarrow R_3", r"R_3 - 2R_2", r"C_3 - 3C_2", r"-R_3"]

ALT = ("Seven 3 by 3 matrices joined by six arrows, four matrices in the top row and three in the bottom row. The "
       "first is diag(2, 4, 6) and the last is diag(2, 2, 12). The arrows are labelled C2 plus C3, R3 minus R2, swap "
       "R2 and R3, R3 minus 2 R2, C3 minus 3 C2, and minus R3. The frames in between are: rows (2,0,0), (0,4,0), "
       "(0,6,6); rows (2,0,0), (0,4,0), (0,2,6); rows (2,0,0), (0,2,6), (0,4,0); rows (2,0,0), (0,2,6), (0,0,-12); "
       "rows (2,0,0), (0,2,0), (0,0,-12). Entries off the diagonal that are not zero are shaded. Row moves are drawn "
       "in one colour and column moves in another.")

S = 0.3


def matrix(c, m, x0, y0):
    for i in range(3):
        for j in range(3):
            x, y = x0 + j * S, y0 - (i + 1) * S
            if i != j and m[i][j] != 0:
                c.region([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color="series3")
            c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4)
            c.label((x + S / 2, y + S / 2), str(m[i][j]), pos="center", size="scriptsize", gap=0)


@figure("a6-pidm-opening", size=(FULL, 2.1), alt=ALT)
def opening(c):
    dx, dy = 1.45, 1.45
    spots = [(k * dx, 0.0) for k in range(4)] + [(k * dx + dx / 2, -dy) for k in range(3)]
    for n, m in enumerate(F):
        matrix(c, m, *spots[n])
    for n, op in enumerate(OPS):
        (x0, y0), (x1, y1) = spots[n], spots[n + 1]
        color = "series1" if op.startswith("C") else "series2"
        if y0 == y1:
            a, b = (x0 + 3 * S + 0.08, y0 - 1.5 * S), (x1 - 0.08, y1 - 1.5 * S)
            c.arrow(a, b, color=color, width=0.6)
            c.label(((a[0] + b[0]) / 2, a[1] + 0.05), op, pos="above", size="scriptsize", color=color)
        else:
            ym = (y0 - 3 * S + y1) / 2
            pts = [(x0 + 1.5 * S, y0 - 3 * S - 0.06), (x0 + 1.5 * S, ym), (x1 + 1.5 * S, ym), (x1 + 1.5 * S, y1 + 0.06)]
            c.path(pts, color=color, width=0.6, arrow="->")
            c.label(((x0 + x1) / 2 + 1.5 * S, ym), op, pos="above", size="scriptsize", color=color)
