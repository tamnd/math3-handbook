"""A9, Chapter 4, fig:kill-opening. The matrix of the Killing form of sl_2 in the basis e, h, f.

The program computes the matrix from the bracket table and checks its three nonzero entries and its determinant.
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


K = killing(3, table(3, {(0, 1): {0: -2}, (0, 2): {1: 1}, (1, 2): {2: -2}}))
assert K == [[0, 0, 4], [0, 8, 0], [4, 0, 0]]
assert K[1][1] * (K[0][0] * K[2][2] - K[0][2] * K[2][0]) == -128

ALT = ("A 3 by 3 matrix with rows and columns named e, h and f. The entries at (e, f) and (f, e) are 4 and the entry at "
       "(h, h) is 8, all shaded. The other six entries are 0. On the right stand kappa(e, f) = 4 and kappa(h, h) = 8.")


@figure("a9-kill-opening", size=(FULL, 1.6), alt=ALT)
def opening(c):
    matrix(c, K, ["e", "h", "f"], 0, 0, 0.4)
    c.label((1.6, -0.35), r"\kappa(e, f) = \kappa(f, e) = 4", pos="right", size="footnotesize")
    c.label((1.6, -0.75), r"\kappa(h, h) = 8", pos="right", size="footnotesize")
