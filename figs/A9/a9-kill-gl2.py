"""A9, Chapter 4, fig:kill-gl2. The Killing form of gl_2 and its radical along the identity.

The program computes the matrix in the basis E_11, E_12, E_21, E_22. It checks its six nonzero entries, that the
identity is in the radical, and that the form on diag(a, d) is 2(a - d)^2.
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


def plane(c, x0, y0, r, xname, yname):
    """Axes of a plane with its origin at (x0, y0) and half-width r."""
    c.arrow((x0 - r, y0), (x0 + r + 0.1, y0), color="muted", width=0.5)
    c.arrow((x0, y0 - r), (x0, y0 + r + 0.1), color="muted", width=0.5)
    c.label((x0 + r + 0.12, y0), xname, pos="right", size="footnotesize")
    c.label((x0, y0 + r + 0.12), yname, pos="above", size="footnotesize")


UNITS = [(0, 0), (0, 1), (1, 0), (1, 1)]


def br(i, j):
    (a, b), (c, d) = UNITS[i], UNITS[j]
    out = [Fraction(0)] * 4
    if b == c:
        out[UNITS.index((a, d))] += 1
    if d == a:
        out[UNITS.index((c, b))] -= 1
    return out


K = killing(4, br)
assert K == [[2, 0, 0, -2], [0, 0, 4, 0], [0, 4, 0, 0], [-2, 0, 0, 2]]
assert all(row[0] + row[3] == 0 for row in K)
U = 0.36


def q(a, d):
    return K[0][0] * a * a + 2 * K[0][3] * a * d + K[3][3] * d * d


assert all(q(t, t) == 0 and q(t + 1, t) == 2 and q(t, t + 1) == 2 for t in range(-3, 4))

ALT = ("Left: a 4 by 4 matrix in the basis E_11, E_12, E_21, E_22. The entries 2, -2, -2, 2 in the four corners and the "
       "two entries 4 in the middle are shaded, the others are 0. Right: a plane with the axes a and d. A thick line "
       "a = d is named rad kappa and holds the point I. Two thin lines on its two sides are named kappa = 2.")


@figure("a9-kill-gl2", size=(FULL, 1.95), alt=ALT)
def gl2(c):
    matrix(c, K, ["E_{11}", "E_{12}", "E_{21}", "E_{22}"], 0, 0.75, 0.37)
    x0 = 3.1
    plane(c, x0, 0, 0.8, "a", "d")
    r = 0.72
    c.segment((x0 - r, -r), (x0 + r, r), color="accent", width=1.6)
    c.segment((x0 - r + U, -r), (x0 + r, r - U), color="ink", width=0.6)
    c.segment((x0 - r, -r + U), (x0 + r - U, r), color="ink", width=0.6)
    c.point((x0 + U, U), color="ink")
    c.label((x0 + U + 0.03, U - 0.02), "I", pos="below right", size="footnotesize", gap=1)
    c.label((x0 + r, r), r"\operatorname{rad} \kappa", pos="right", color="accent", size="footnotesize")
    c.label((x0 + r, r - U), r"\kappa = 2", pos="right", size="footnotesize")
    c.label((x0 - r, -r + U), r"\kappa = 2", pos="left", size="footnotesize")
