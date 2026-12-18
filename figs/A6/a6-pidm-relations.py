"""A6, Chapter 4, fig:pidm-relations. The relation lattice of G = Z^2 / A Z^2 with A = [[2, -2], [2, 4]].

The columns (2, 2) and (-2, 4) of A span the lattice A Z^2. The program lists the points of Z^2 in the half-open cell
{s (2, 2) + t (-2, 4) : 0 <= s, t < 1}, checks that there are |det A| = 12 of them, and checks that the map
v -> (v_1 mod 2, (v_2 - v_1) mod 6), which comes from the row move R2 - R1 and the column move C2 + C1 that take A to
diag(2, 6), sends them one to one onto Z/2 + Z/6 and kills both columns of A.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

U, V = (2, 2), (-2, 4)
DET = U[0] * V[1] - U[1] * V[0]
assert DET == 12


def coords(p):
    """(s, t) with p = s U + t V."""
    x, y = p
    s = Fraction(x * V[1] - y * V[0], DET)
    t = Fraction(U[0] * y - U[1] * x, DET)
    return s, t


CELL = [(x, y) for x in range(-3, 4) for y in range(-1, 8) if all(0 <= c < 1 for c in coords((x, y)))]
assert len(CELL) == 12


def phi(p):
    return p[0] % 2, (p[1] - p[0]) % 6


assert sorted(phi(p) for p in CELL) == [(a, b) for a in range(2) for b in range(6)]
assert phi(U) == (0, 0) and phi(V) == (0, 0)
# P A Q = diag(2, 6) with P = [[1, 0], [-1, 1]] and Q = [[1, 1], [0, 1]].
P, Q, A = [[1, 0], [-1, 1]], [[1, 1], [0, 1]], [[2, -2], [2, 4]]
PA = [[sum(P[i][k] * A[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
assert [[sum(PA[i][k] * Q[k][j] for k in range(2)) for j in range(2)] for i in range(2)] == [[2, 0], [0, 6]]

X0, X1, Y0, Y1 = -4, 4, -1, 7
LAT = [(x, y) for x in range(X0, X1 + 1) for y in range(Y0, Y1 + 1)]
SUB = [p for p in LAT if all(c.denominator == 1 for c in coords(p))]

ALT = ("Two panels. Left: the integer points with x from -4 to 4 and y from -1 to 7. The points of the sublattice "
       "spanned by (2, 2) and (-2, 4) are drawn larger; arrows go from the origin to (2, 2) and to (-2, 4), and the "
       "parallelogram with corners (0, 0), (2, 2), (0, 6), (-2, 4) is tinted. The 12 integer points in it, counted "
       "with the corner at the origin, are coloured. Right: a grid of 2 rows and 6 columns, one cell for each element "
       "(a, b) of Z/2 plus Z/6, labelled with the pair (a, b).")

D = 0.55


@figure("a6-pidm-relations", size=(FULL, 2.6), panels=2, ratios=(1.15, 1.0), alt=ALT)
def relations(left, right):
    left.region([(0, 0), U, (U[0] + V[0], U[1] + V[1]), V], color="series1")
    for p in LAT:
        if p in CELL:
            continue
        left.point(p, r=2.0 if p in SUB else 0.9, color="ink" if p in SUB else "muted")
    for p in CELL:
        left.point(p, r=1.7, color="series1")
    left.arrow((0, 0), U, color="series2", width=0.8)
    left.arrow((0, 0), V, color="series2", width=0.8)
    left.label(U, "(2, 2)", pos="right", size="scriptsize", color="series2")
    left.label(V, "(-2, 4)", pos="above left", size="scriptsize", color="series2")
    left.label((0, 0), "0", pos="below", size="scriptsize")
    for a in range(2):
        for b in range(6):
            x, y = b * D * 2, (1 - a) * D * 2
            right.path([(x, y), (x + 2 * D, y), (x + 2 * D, y + 2 * D), (x, y + 2 * D)], closed=True, color="muted",
                       width=0.4)
            right.label((x + D, y + D), f"({a}, {b})", pos="center", size="scriptsize", gap=0, color="series1")
    right.label((6 * D, 4 * D + 0.05), r"\mathbb{Z}/2 \oplus \mathbb{Z}/6", pos="above", size="footnotesize")
    right.label((0, 3 * D), "a = 0", pos="left", size="scriptsize")
    right.label((0, D), "a = 1", pos="left", size="scriptsize")
