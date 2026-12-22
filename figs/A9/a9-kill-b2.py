"""A9, Chapter 4, fig:kill-b2. The Killing form of b_2 and its radical.

The program computes the matrix in the basis E_11, E_22, E_12 and checks that the form is (x_11 - x_22)^2.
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


K = killing(3, table(3, {(0, 2): {2: 1}, (1, 2): {2: -1}}))
assert K == [[1, -1, 0], [-1, 1, 0], [0, 0, 0]]
U = 0.36   # the length of the unit in the plane


def q(a, b):
    return K[0][0] * a * a + 2 * K[0][1] * a * b + K[1][1] * b * b


assert all(q(t, t) == 0 and q(t + 1, t) == 1 and q(t, t + 1) == 1 for t in range(-3, 4))

ALT = ("Left: a 3 by 3 matrix in the basis E_11, E_22, E_12, with the entries 1, -1, -1, 1 shaded in the top left corner "
       "and 0 elsewhere. Right: a plane with the axes x_11 and x_22. A thick line x_11 = x_22 is named rad kappa. Two "
       "thin lines on its two sides, one unit away along the axes, are named kappa = 1.")


@figure("a9-kill-b2", size=(FULL, 1.9), alt=ALT)
def b2(c):
    matrix(c, K, ["E_{11}", "E_{22}", "E_{12}"], 0, 0.6, 0.4)
    x0 = 3.0
    plane(c, x0, 0, 0.8, "x_{11}", "x_{22}")
    r = 0.72
    c.segment((x0 - r, -r), (x0 + r, r), color="accent", width=1.6)
    c.segment((x0 - r + U, -r), (x0 + r, r - U), color="ink", width=0.6)
    c.segment((x0 - r, -r + U), (x0 + r - U, r), color="ink", width=0.6)
    c.label((x0 + r, r), r"\operatorname{rad} \kappa", pos="right", color="accent", size="footnotesize")
    c.label((x0 + r, r - U), r"\kappa = 1", pos="right", size="footnotesize")
    c.label((x0 - r, -r + U), r"\kappa = 1", pos="left", size="footnotesize")
