"""A8, Chapter 11, fig:modr-decomposition. The decomposition matrices of S_4 at p = 2 and p = 3.

The program takes the table of S_4 of Chapter 4 on the classes 1, (1 2), (1 2)(3 4), (1 2 3), (1 2 3 4), checks the
row orthogonality, and solves chi = sum_j d_j phi_j on the p-regular classes with exact fractions. For p = 2 the
Brauer characters are those of 1 and V_0, the restriction of chi_2; for p = 3 they are the restrictions of 1, sgn,
chi_3 and chi_3'. It checks that every entry is a nonnegative integer.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

SIZES = [1, 6, 3, 8, 6]
NAMES = ["1", r"\operatorname{sgn}", r"\chi_2", r"\chi_3", r"\chi_3'"]
TABLE = [[1, 1, 1, 1, 1], [1, -1, 1, 1, -1], [2, 0, 2, -1, 0], [3, 1, -1, 0, -1], [3, -1, -1, 0, 1]]
for a in range(5):
    for b in range(5):
        assert sum(s * x * y for s, x, y in zip(SIZES, TABLE[a], TABLE[b])) == (24 if a == b else 0)


def solve(m, v):
    # solve x m = v for square m (rows are the phi_j) by Gauss-Jordan over the rationals
    n = len(m)
    a = [[Fraction(m[j][i]) for j in range(n)] + [Fraction(v[i])] for i in range(n)]
    for col in range(n):
        piv = next(i for i in range(col, n) if a[i][col] != 0)
        a[col], a[piv] = a[piv], a[col]
        a[col] = [x / a[col][col] for x in a[col]]
        for i in range(n):
            if i != col:
                a[i] = [x - a[i][col] * y for x, y in zip(a[i], a[col])]
    return [a[i][n] for i in range(n)]


def decomposition(reg, simples):
    phis = [[TABLE[s][c] for c in reg] for s in simples]
    rows = [solve(phis, [TABLE[r][c] for c in reg]) for r in range(5)]
    assert all(x.denominator == 1 and x >= 0 for row in rows for x in row)
    return [[int(x) for x in row] for row in rows]


D2 = decomposition([0, 3], [0, 2])
D3 = decomposition([0, 1, 2, 4], [0, 1, 3, 4])
assert D2 == [[1, 0], [1, 0], [0, 1], [1, 1], [1, 1]]
assert D3 == [[1, 0, 0, 0], [0, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]

ALT = ("Two grids side by side. Left, p = 2: five rows for 1, sgn, chi_2, chi_3, chi_3' and two columns for the "
       "simple modules 1 and V_0; filled cells at (1, 1), (sgn, 1), (chi_2, V_0), and both cells of the rows of "
       "chi_3 and chi_3'. Right, p = 3: the same rows and four columns 1, sgn, W, W tensor sgn; filled cells on the "
       "diagonal for 1, sgn, chi_3, chi_3', and the row of chi_2 filled under 1 and sgn.")


def grid(c, x0, D, cols, col):
    s = 0.55
    for i, row in enumerate(D):
        y = 2.6 - i * s
        c.label((x0 - 0.15, y + s / 2), NAMES[i], pos="left", size="scriptsize")
        for j, d in enumerate(row):
            x = x0 + j * s
            c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="muted", width=0.4,
                      fill=tint(col, 0.55) if d else None)
            if d:
                c.label((x + s / 2, y + s / 2), str(d), pos="center", size="scriptsize")
    for j, name in enumerate(cols):
        c.label((x0 + j * s + s / 2, 3.15 + s / 2), name, pos="center", size="scriptsize")


@figure("a8-modr-decomposition", size=(FULL, 1.9), alt=ALT)
def decomposition_fig(c):
    c.view(-0.4, 13.0, -0.4, 4.2)
    grid(c, 2.5, D2, ["1", "V_0"], "series1")
    c.text((3.05, -0.1), r"$p = 2$", size="footnotesize")
    grid(c, 8.6, D3, ["1", r"\operatorname{sgn}", "W", r"W'"], "series2")
    c.text((9.7, -0.1), r"$p = 3$", size="footnotesize")
