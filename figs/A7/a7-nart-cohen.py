"""A7, Chapter 3, fig:nart-cohen. A rising chain of ideals of k[x_1, x_2, ...] that are not finitely generated.

Row J_1 holds the even variables; each later row adds the next odd variable. The union is m = (x_1, x_2, ...). The
program checks that the rows rise, that each row holds infinitely many even variables, so it is not finitely
generated, and that every variable lies in some row, so the union is m.
"""

from mhb.figlib import WIDE, figure, tint

NV = 8
ROWS = 4


def row(n, upto=200):
    """The variables of J_n: the even ones, and the odd ones x_1, x_3, ..., x_{2n-3}."""
    return {i for i in range(1, upto) if i % 2 == 0 or i <= 2 * n - 3}


assert all(row(n) < row(n + 1) for n in range(1, 30))
assert all(any(i in row(n) for n in range(1, 200)) for i in range(1, 100))   # the union is every variable
assert all(len([i for i in row(n) if i % 2 == 0]) >= 99 for n in range(1, 30))   # each row has infinitely many

ALT = ("Five rows of eight dots, standing for the variables x_1 to x_8, with three dots after each row. Row J_1 fills "
       "the even variables. Row J_2 fills x_1 too, row J_3 adds x_3, row J_4 adds x_5. The last row, m, has every "
       "dot filled.")

COL = "accent"
DX, DY = 0.36, 0.38


@figure("a7-nart-cohen", size=(WIDE, 2.3), alt=ALT)
def cohen(c):
    for r in range(ROWS + 1):
        y = (ROWS - r) * DY
        name = f"J_{r + 1}" if r < ROWS else r"\mathfrak{m}"
        c.label((0.25, y), name, pos="left", size="footnotesize")
        for i in range(1, NV + 1):
            filled = (i in row(r + 1)) if r < ROWS else True
            c.point((0.3 + i * DX, y), color=COL, hollow=not filled)
        c.label((0.3 + (NV + 0.9) * DX, y), r"\cdots", pos="center", size="footnotesize")
    for i in range(1, NV + 1):
        c.label((0.3 + i * DX, (ROWS + 0.1) * DY), f"x_{i}", pos="above", size="scriptsize")
