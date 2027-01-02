"""D6, Chapter 5, fig:qsym-pieces. The eight semistandard tableaux of shape (2, 1) with entries at most 3, grouped by
their standardization.

The program lists the fillings a b | c with a <= b, a < c and entries in {1, 2, 3}, and checks that there are eight.
It standardizes each one (cells by entry, ties from left to right, as in def:qsym-standardization) and checks that
there are two standard tableaux: 1 2 | 3 with descent set {2} and 1 3 | 2 with descent set {1}. It checks that each
one gets four fillings, and that the fillings of 1 2 | 3 are those with a <= b < c and the fillings of 1 3 | 2 are
those with a < c <= b, so that the two groups give F_{3,{2}} and F_{3,{1}} in three variables.
"""

from itertools import product

from mhb.figlib import FULL, figure

SHAPE = [(0, 0), (0, 1), (1, 0)]
FILLS = [dict(zip(SHAPE, (a, b, c))) for a, b, c in product((1, 2, 3), repeat=3) if a <= b and a < c]
assert len(FILLS) == 8


def std(u):
    order = sorted(u, key=lambda cell: (u[cell], cell[1]))
    return {cell: k + 1 for k, cell in enumerate(order)}


def des(t):
    pos = {v: cell for cell, v in t.items()}
    return {k for k in range(1, len(t)) if pos[k + 1][0] > pos[k][0]}


T12 = {(0, 0): 1, (0, 1): 2, (1, 0): 3}
T13 = {(0, 0): 1, (0, 1): 3, (1, 0): 2}
assert des(T12) == {2} and des(T13) == {1}
GROUPS = [(T12, [u for u in FILLS if std(u) == T12]), (T13, [u for u in FILLS if std(u) == T13])]
assert all(std(u) in (T12, T13) for u in FILLS)
assert [len(g) for _, g in GROUPS] == [4, 4]
assert all(u[(0, 0)] <= u[(0, 1)] < u[(1, 0)] for u in GROUPS[0][1])
assert all(u[(0, 0)] < u[(1, 0)] <= u[(0, 1)] for u in GROUPS[1][1])

B, S = 0.3, 0.24          # the cells of the standard tableaux and of the small tableaux
GAP = 0.14
WIDTH = 4 * 2 * S + 3 * GAP
X0 = [0.0, WIDTH + 0.5]
Y_SMALL = -1.05

ALT = ("Two groups side by side. Each group has a standard tableau of shape (2, 1) on top, drawn with larger cells, "
       "and four smaller semistandard tableaux below it, with an arrow from each small tableau up to the standard "
       "one. Left group: the standard tableau 1 2 over 3, with descent set {2}, above the tableaux 1 1 over 2, "
       "1 1 over 3, 1 2 over 3 and 2 2 over 3, and the label F_{3,{2}} at the bottom. Right group: the standard "
       "tableau 1 3 over 2, with descent set {1}, above the tableaux 1 2 over 2, 1 3 over 2, 1 3 over 3 and "
       "2 3 over 3, and the label F_{3,{1}} at the bottom.")


def tableau(c, x0, y0, size, filling, color="ink"):
    for (i, j), v in filling.items():
        x, y = x0 + j * size, y0 - i * size
        c.polygon([(x, y), (x + size, y), (x + size, y - size), (x, y - size)], width=0.6, color=color)
        c.label((x + size / 2, y - size / 2), str(v), pos="center", size="small")


@figure("d6-qsym-pieces", size=(FULL, 2.1), alt=ALT)
def pieces(c):
    for (t, group), x0, d, name in zip(GROUPS, X0, ("2", "1"), ("2", "1")):
        top_x = x0 + WIDTH / 2 - B
        tableau(c, top_x, 0.0, B, t, color="accent")
        c.label((top_x + 2 * B + 0.1, -B / 2), r"\operatorname{Des} = \{" + d + r"\}", pos="right", size="small")
        for k, u in enumerate(group):
            ux = x0 + k * (2 * S + GAP)
            tableau(c, ux, Y_SMALL, S, u)
            start = (ux + S, Y_SMALL + 0.05)
            end = (top_x + B + (k - 1.5) * 0.12, -2 * B - 0.05)
            c.arrow(start, end, width=0.5, color="muted")
        c.label((x0 + WIDTH / 2, Y_SMALL - 2 * S - 0.18), "F_{3, \\{" + name + "\\}}", pos="center", size="small")
