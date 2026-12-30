"""F11, Chapter 11, fig:sipr-tables. Four tables of groups with four elements.

Four multiplication tables in a row. T1 is addition modulo 4 on 0, 1, 2, 3. T2 is multiplication of the complex
numbers 1, i, -1, -i. T3 is multiplication modulo 8 on 1, 3, 5, 7. T4 is the Klein four-group on e, a, b, c. Each
cell is tinted by the position of its entry in the list of names of its own table, so two tables with the same
pattern of tints are isomorphic by the map that keeps the positions.

The program checks that each table is a group, that the renamings 0, 1, 2, 3 to 1, i, -1, -i and 1, 3, 5, 7 to
e, a, b, c are isomorphisms, that T1 and T2 have one pattern and T3 and T4 another, that the two patterns differ,
and that each entry fits in its cell.
"""

from itertools import product

from mhb.figlib import figure
from mhb.figlib.tikz import text_size

CM = 1 / 2.54                                   # text_size gives centimetres, the canvas is in inches


def gaussian(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]       # 1, i, -1, -i
GROUPS = [
    ("T_1", "+", ["0", "1", "2", "3"], lambda j, k: (j + k) % 4),
    ("T_2", r"\cdot", ["1", "i", "-1", "-i"], lambda j, k: UNITS.index(gaussian(UNITS[j], UNITS[k]))),
    ("T_3", r"\cdot", ["1", "3", "5", "7"], lambda j, k: [1, 3, 5, 7].index((2 * j + 1) * (2 * k + 1) % 8)),
    ("T_4", r"\cdot", ["e", "a", "b", "c"], lambda j, k: j ^ k),
]
TABLES = [[[op(j, k) for k in range(4)] for j in range(4)] for _, _, _, op in GROUPS]

for t in TABLES:                                 # a group: identity at position 0, inverses, associativity
    assert all(t[0][k] == k and t[k][0] == k for k in range(4))
    assert all(any(t[j][k] == 0 for k in range(4)) for j in range(4))
    assert all(t[t[a][b]][c] == t[a][t[b][c]] for a, b, c in product(range(4), repeat=3))
assert TABLES[0] == TABLES[1] and TABLES[2] == TABLES[3]           # the renamings keep the positions
assert TABLES[0] != TABLES[2]
assert sorted(TABLES[0][j][j] for j in range(4)) == [0, 0, 2, 2]   # Z/4 has elements of order 4
assert all(TABLES[2][j][j] == 0 for j in range(4))                 # V4 has none

TINTS = ["series1", "series2", "series3", "series4"]
CELL = 0.24
GAP = 0.13
X0, YTOP = 0.04, 1.25
TW = 5 * CELL
W = X0 + 4 * TW + 3 * GAP + 0.04
H = YTOP + 0.3
assert W <= 5.35
for _, sym, names, _ in GROUPS:
    for t in names + [sym]:
        w, h = text_size(t, "scriptsize")
        assert w * CM < CELL - 0.04 and h * CM < CELL - 0.04, t

ALT = ("Four group tables of size 4 by 4 in a row, with the names of the elements along the top and the left. T1 is "
       "addition modulo 4 of 0, 1, 2, 3. T2 is multiplication of 1, i, -1, -i. T3 is multiplication modulo 8 of 1, 3, "
       "5, 7. T4 is the Klein four-group on e, a, b, c. The cells are colored by the position of the entry. T1 and T2 "
       "show the same pattern of colors, and T3 and T4 show a second pattern, with the identity along the diagonal.")


@figure("f11-sipr-tables", size=(W, H), alt=ALT)
def tables(c):
    c.view(0, W, 0, H)
    for g, (title, sym, names, _) in enumerate(GROUPS):
        left = X0 + g * (TW + GAP)
        c.label((left + TW / 2 + CELL / 2, YTOP + 0.15), title, pos="center", size="footnotesize")
        c.label((left + CELL / 2, YTOP - CELL / 2), sym, pos="center", size="scriptsize")
        for k in range(4):
            c.label((left + (k + 1.5) * CELL, YTOP - CELL / 2), names[k], pos="center", size="scriptsize")
            c.label((left + CELL / 2, YTOP - (k + 1.5) * CELL), names[k], pos="center", size="scriptsize")
        for j, k in product(range(4), repeat=2):
            x0, y1 = left + (k + 1) * CELL, YTOP - (j + 1) * CELL
            v = TABLES[g][j][k]
            c.region([(x0, y1 - CELL), (x0 + CELL, y1 - CELL), (x0 + CELL, y1), (x0, y1)], color=TINTS[v], k=0.72)
            c.label((x0 + CELL / 2, y1 - CELL / 2), names[v], pos="center", size="scriptsize")
        for i in range(6):
            color, width = ("muted", 0.5) if i == 1 else ("light", 0.4)
            c.path([(left + i * CELL, YTOP), (left + i * CELL, YTOP - TW)], color=color, width=width)
            c.path([(left, YTOP - i * CELL), (left + TW, YTOP - i * CELL)], color=color, width=width)
