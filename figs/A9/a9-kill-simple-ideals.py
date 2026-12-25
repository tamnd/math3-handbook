"""A9, Chapter 4, fig:kill-simple-ideals. The two ideals of so_4 and the matrix of its Killing form.

The program builds P_1 = M_23, P_2 = M_31, P_3 = M_12, Q_i = M_i4 with M_ab = E_ba - E_ab, and the basis X_i = (P_i + Q_i)/2,
Y_i = (P_i - Q_i)/2. It checks the bracket tables of both ideals, that they commute, and the matrix of the form.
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


def m(a, b):
    return [[Fraction(int((r, s) == (b, a)) - int((r, s) == (a, b))) for s in range(1, 5)] for r in range(1, 5)]


def comb(a, x, b, y):
    return [[a * p + b * q for p, q in zip(r, s)] for r, s in zip(x, y)]


def mul(a, b):
    return [[sum(a[r][k] * b[k][s] for k in range(4)) for s in range(4)] for r in range(4)]


def bracket(a, b):
    return comb(1, mul(a, b), -1, mul(b, a))


P, Q = [m(2, 3), m(3, 1), m(1, 2)], [m(1, 4), m(2, 4), m(3, 4)]
HALF = Fraction(1, 2)
X = [comb(HALF, p, HALF, q) for p, q in zip(P, Q)]
Y = [comb(HALF, p, -HALF, q) for p, q in zip(P, Q)]
ZERO = comb(0, P[0], 0, P[0])
for i in range(3):
    j, l = (i + 1) % 3, (i + 2) % 3
    assert bracket(X[i], X[j]) == X[l] and bracket(Y[i], Y[j]) == Y[l]
    assert all(bracket(X[i], y) == ZERO for y in Y)
RULES = {}
for s in (0, 3):
    RULES.update({(s, s + 1): {s + 2: 1}, (s + 1, s + 2): {s: 1}, (s, s + 2): {s + 1: -1}})
K = killing(6, table(6, RULES))
assert K == [[-2 if i == j else 0 for j in range(6)] for i in range(6)]

TX, TY = comb(2, X[0], 0, X[0]), comb(2, Y[0], 0, Y[0])
ALT = ("A 6 by 6 matrix with rows and columns X_1, X_2, X_3, Y_1, Y_2, Y_3. The diagonal entries are -2. Each of the "
       "two blocks off the diagonal holds one 0, and the other cells are empty. The top left block is shaded and "
       "named I, the bottom right block is shaded and named I perp. On the right are the 4 by 4 matrices of 2X_1, "
       "with rows (0, 0, 0, -1), (0, 0, -1, 0), (0, 1, 0, 0), (1, 0, 0, 0), and of 2Y_1, with rows (0, 0, 0, 1), (0, "
       "0, -1, 0), (0, 1, 0, 0), (-1, 0, 0, 0).")
S, T = 0.31, 0.24


def small(c, a, name, x0, y0):
    c.label((x0 - 0.05, y0 - 2 * T), name + " =", pos="left", size="footnotesize")
    c.path([(x0 + 0.06, y0), (x0, y0), (x0, y0 - 4 * T), (x0 + 0.06, y0 - 4 * T)], width=0.6)
    c.path([(x0 + 4 * T - 0.02, y0), (x0 + 4 * T + 0.04, y0), (x0 + 4 * T + 0.04, y0 - 4 * T),
            (x0 + 4 * T - 0.02, y0 - 4 * T)], width=0.6)
    for r in range(4):
        for s in range(4):
            c.label((x0 + (s + 0.5) * T, y0 - (r + 0.5) * T), str(a[r][s]), pos="center", size="scriptsize",
                    color="ink" if a[r][s] else "muted")


@figure("a9-kill-simple-ideals", size=(FULL, 2.4), alt=ALT)
def ideals(c):
    names = ["X_1", "X_2", "X_3", "Y_1", "Y_2", "Y_3"]
    for i in range(6):
        c.label((-0.05, -(i + 0.5) * S), names[i], pos="left", size="footnotesize")
        c.label(((i + 0.5) * S, 0.03), names[i], pos="above", size="footnotesize")
        for j in range(6):
            a, b = j * S, -(i + 1) * S
            c.polygon([(a, b), (a + S, b), (a + S, b + S), (a, b + S)], color="muted", width=0.4,
                      fill=tint("accent", 0.75) if (i < 3) == (j < 3) else None)
            if K[i][j]:
                c.label((a + S / 2, b + S / 2), str(K[i][j]), pos="center", size="footnotesize")
    for a in (0, 3 * S):
        c.polygon([(a, -a - 3 * S), (a + 3 * S, -a - 3 * S), (a + 3 * S, -a), (a, -a)], color="accent", width=1.0)
    c.label((4.5 * S, -1.5 * S), "0", pos="center")
    c.label((1.5 * S, -4.5 * S), "0", pos="center")
    c.label((6 * S + 0.05, -4.5 * S), r"I^{\perp}", pos="right", color="accent", size="footnotesize")
    c.label((6 * S + 0.05, -1.5 * S), "I", pos="right", color="accent", size="footnotesize")
    small(c, TX, "2X_1", 3.0, 0.1)
    small(c, TY, "2Y_1", 3.0, -1.02)
