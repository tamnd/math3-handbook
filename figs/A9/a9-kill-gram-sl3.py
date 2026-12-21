"""A9, Chapter 4, fig:kill-gram-sl3. The matrix of the Killing form of sl_3.

The program computes ad x on sl_3 in the basis E_12, E_13, E_21, E_23, E_31, E_32, h_1, h_2 from the 3 x 3 matrices.
It checks that the matrix is 6 tr(xy), that ten entries are not 0, and that the determinant is -5038848.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint


def killing(d, br):
    """The matrix of tr(ad x_i ad x_j) from br(i, j), the coordinates of [x_i, x_j]."""
    ad = [[br(i, a) for a in range(d)] for i in range(d)]   # ad[i][a][b] is the coefficient of x_b in [x_i, x_a]
    return [[sum(ad[i][a][b] * ad[j][b][a] for a in range(d) for b in range(d)) for j in range(d)] for i in range(d)]


def table(d, rules):
    """The bracket of a table {(i, j): {l: c}} with i < j, extended by skew symmetry."""
    def br(i, j):
        sign, r = (1, rules.get((i, j))) if (i, j) in rules else (-1, rules.get((j, i), {}))
        return [Fraction(sign * r.get(l, 0)) for l in range(d)]
    return br


def matrix(c, k, names, x0, y0, s, size="footnotesize", zeros=True):
    """Draw the matrix k with its top left corner at (x0, y0), cells of side s, and shade the nonzero entries."""
    d = len(k)
    for i in range(d):
        c.label((x0 - 0.06, y0 - (i + 0.5) * s), names[i], pos="left", size=size)
        c.label((x0 + (i + 0.5) * s, y0 + 0.04), names[i], pos="above", size=size)
        for j in range(d):
            a, b = x0 + j * s, y0 - (i + 1) * s
            c.polygon([(a, b), (a + s, b), (a + s, b + s), (a, b + s)], color="muted", width=0.4,
                      fill=tint("accent", 0.7) if k[i][j] else None)
            if k[i][j] or zeros:
                c.label((a + s / 2, b + s / 2), str(k[i][j]), pos="center", size=size)


OFF = [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)]


def unit(i, j):
    return [[Fraction(int((r, s) == (i, j))) for s in range(3)] for r in range(3)]


def diag(*a):
    return [[Fraction(a[r] if r == s else 0) for s in range(3)] for r in range(3)]


def mul(a, b):
    return [[sum(a[r][k] * b[k][s] for k in range(3)) for s in range(3)] for r in range(3)]


BASIS = [unit(*p) for p in OFF] + [diag(1, -1, 0), diag(0, 1, -1)]


def br(i, j):
    p, q = mul(BASIS[i], BASIS[j]), mul(BASIS[j], BASIS[i])
    m = [[p[r][s] - q[r][s] for s in range(3)] for r in range(3)]
    return [m[r][s] for r, s in OFF] + [m[0][0], -m[2][2]]   # diag(a, b, c) = a h_1 - c h_2 when a + b + c = 0


def det(m):
    m, d = [row[:] for row in m], Fraction(1)
    for i in range(len(m)):
        p = next(r for r in range(i, len(m)) if m[r][i])
        if p != i:
            m[i], m[p], d = m[p], m[i], -d
        d *= m[i][i]
        for r in range(i + 1, len(m)):
            f = m[r][i] / m[i][i]
            m[r] = [x - f * y for x, y in zip(m[r], m[i])]
    return d


K = killing(8, br)
assert all(K[i][j] == 6 * sum(mul(BASIS[i], BASIS[j])[r][r] for r in range(3)) for i in range(8) for j in range(8))
assert sum(1 for row in K for x in row if x) == 10 and det(K) == -5038848

NAMES = [f"E_{{{i + 1}{j + 1}}}" for i, j in OFF] + ["h_1", "h_2"]
ALT = ("An 8 by 8 grid with rows and columns named E_12, E_13, E_21, E_23, E_31, E_32, h_1, h_2. Six shaded entries 6 "
       "stand where E_ij meets E_ji. In the bottom right corner is a shaded block with the entries 12, -6, -6, 12. The "
       "other 54 cells are empty.")


@figure("a9-kill-gram-sl3", size=(FULL, 2.8), alt=ALT)
def gram(c):
    matrix(c, K, NAMES, 0, 0, 0.31, size="scriptsize", zeros=False)
