"""A8, Chapter 9, fig:ytab-polytabloid. The polytabloid of the tableau 12|3.

The program builds the column group of t = 12|3 as the permutations of {1, 2, 3} that keep each column of t as a set,
and checks that it is {1, (1 3)}. It computes e_t as the signed sum of the tabloids {qt}, a tabloid being the tuple of
the row sets, and checks that e_t = {12|3} - {23|1}.
"""

import itertools

from mhb.figlib import FULL, figure

T = ((1, 2), (3,))
COLS = [{T[i][j] for i in range(len(T)) if j < len(T[i])} for j in range(len(T[0]))]
S3 = [dict(zip((1, 2, 3), p)) for p in itertools.permutations((1, 2, 3))]


def sign(g):
    return (-1) ** sum(1 for a in g for b in g if a < b and g[a] > g[b])


CT = [g for g in S3 if all({g[a] for a in col} == col for col in COLS)]
assert sorted(tuple(g[a] for a in (1, 2, 3)) for g in CT) == [(1, 2, 3), (3, 2, 1)]
E = {}
for g in CT:
    tab = tuple(frozenset(g[a] for a in row) for row in T)
    E[tab] = E.get(tab, 0) + sign(g)
assert E == {(frozenset({1, 2}), frozenset({3})): 1, (frozenset({2, 3}), frozenset({1})): -1}

ALT = ("On the left, a Young tableau with 1 2 in the top row and 3 below the 1, with its first column 1 3 marked "
       "by a thin outline. An arrow leads to the sum: the tabloid 1 2 over 3, minus the tabloid 2 3 over 1. Tabloids "
       "are drawn with lines above and below each row and no lines between the numbers.")


def tableau(c, x0, y0, rows, b):
    for i, row in enumerate(rows):
        for j, a in enumerate(row):
            x, y = x0 + j * b, y0 - i * b
            c.polygon([(x, y), (x + b, y), (x + b, y - b), (x, y - b)], color="ink", width=0.6)
            c.label((x + b / 2, y - b / 2), str(a), pos="center", size="small")


def tabloid(c, x0, y0, rows, w, h):
    for i, row in enumerate(rows):
        y = y0 - i * h
        c.segment((x0, y), (x0 + w, y), color="ink", width=0.8)
        c.label((x0 + w / 2, y - h / 2), r"\ \ ".join(str(a) for a in row), pos="center", size="small")
    c.segment((x0, y0 - len(rows) * h), (x0 + w, y0 - len(rows) * h), color="ink", width=0.8)


@figure("a8-ytab-polytabloid", size=(FULL, 1.2), alt=ALT)
def polytabloid(c):
    b = 0.5
    tableau(c, 0, 0, T, b)
    c.polygon([(0.05, -0.05), (b - 0.05, -0.05), (b - 0.05, -2 * b + 0.05), (0.05, -2 * b + 0.05)], color="accent",
              width=0.8)
    c.label((b / 2, -2 * b - 0.15), r"C_t = \{1, (1\ 3)\}", pos="below", size="small")
    c.arrow((1.3, -b / 2), (2.3, -b / 2), color="muted", width=0.6)
    c.label((2.95, -b / 2), r"e_t \;=", pos="center")
    w = 1.0
    tabloid(c, 3.6, 0, [(1, 2), (3,)], w, b)
    c.label((5.05, -b / 2), "-", pos="center")
    tabloid(c, 5.5, 0, [(2, 3), (1,)], w, b)
