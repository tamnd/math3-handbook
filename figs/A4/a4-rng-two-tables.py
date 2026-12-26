"""A4, Chapter 1, fig:rng-two-tables. The addition and the multiplication tables of Z/6, side by side.

A ring has two tables. In the addition table each row is a shift of the row above, each element appears once in each
row, and the cells with the sum 0 are shaded: (Z/6, +) is a group. In the multiplication table the cells with the
product 0 are shaded and the cells with the product 1 are ringed. Only the rows 1 and 5 hold a 1. The program checks
that each row of the addition table is a permutation, and the distributive law a(b + c) = ab + ac for all triples.
"""

from mhb.figlib import FULL, figure, style, tint

N = 6
E = list(range(N))
ADD = [[(a + b) % N for b in E] for a in E]
MUL = [[a * b % N for b in E] for a in E]
assert all(sorted(r) == E for r in ADD)
assert all(MUL[a][ADD[b][c]] == ADD[MUL[a][b]][MUL[a][c]] for a in E for b in E for c in E)
assert [a for a in E if 1 in MUL[a]] == [1, 5]

ALT = ("Two six by six tables with headings 0 to 5. The left table is addition modulo 6; the cells that hold 0 are "
       "shaded: the top left corner and the diagonal that rises from the row of 5 to the row of 1. The right table "
       "is multiplication modulo 6; the cells that hold 0 are shaded, the first row and column among them, and the "
       "cells that hold 1 are ringed, in the rows of 1 and 5.")


def table(c, vals, op):
    for i in E:
        y = N - 1 - i
        c.label((-0.5, y + 0.5), str(i), pos="center", size="footnotesize")
        c.label((i + 0.5, N + 0.45), str(i), pos="center", size="footnotesize")
        for j in E:
            v = vals[i][j]
            fill = tint("ink", 0.55) if v == 0 else tint("series1", 0.85)
            c.path([(j, y), (j + 1, y), (j + 1, y + 1), (j, y + 1)], closed=True, color="white", width=0.6,
                   fill=fill)
            c.label((j + 0.5, y + 0.5), str(v), pos="center", size="footnotesize",
                    color="white" if v == 0 else "ink")
            if op == r"\cdot" and v == 1:
                c.circle((j + 0.5, y + 0.5), 0.4, color="ink", width=style.VECTOR)
    c.label((-0.5, N + 0.45), op, pos="center", size="footnotesize")


@figure("a4-rng-two-tables", size=(FULL, 2.4), panels=2, alt=ALT)
def two_tables(a, m):
    table(a, ADD, "+")
    a.caption = r"$(\mathbb{Z}/6, +)$"
    table(m, MUL, r"\cdot")
    m.caption = r"$(\mathbb{Z}/6, \cdot)$"
