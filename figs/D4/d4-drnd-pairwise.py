"""D4, Chapter 11, fig:drnd-pairwise. The pairwise independent bits of prop:drnd-pairwise-bits for b = 3.

The rows are the 8 values of (B_1, B_2, B_3) in {0, 1}^3, in increasing binary order, and the columns are the parities
Y_S = sum of B_i over i in S, modulo 2, for the 7 nonempty S of {1, 2, 3}, ordered by size and then
lexicographically. A dark cell is a 1. The program checks that each column has four 1s, that each two columns show
each pair 00, 01, 10, 11 in exactly 2 rows, and that the column of {1, 2} is the sum modulo 2 of the columns of {1}
and {2}.
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure

B = 3
ROWS = list(product((0, 1), repeat=B))
COLS = [s for k in range(1, B + 1) for s in combinations(range(1, B + 1), k)]
CELL = {(r, s): sum(row[i - 1] for i in s) % 2 for r, row in enumerate(ROWS) for s in COLS}

assert len(ROWS) == 8 and len(COLS) == 7
assert all(sum(CELL[r, s] for r in range(8)) == 4 for s in COLS)
for s, u in combinations(COLS, 2):
    for pair in product((0, 1), repeat=2):
        assert sum(1 for r in range(8) if (CELL[r, s], CELL[r, u]) == pair) == 2
assert all(CELL[r, (1, 2)] == (CELL[r, (1,)] + CELL[r, (2,)]) % 2 for r in range(8))

ALT = ("A table of 8 rows and 7 columns of square cells. The rows carry the values 000 to 111 of the three bits, and "
       "the columns the sets {1}, {2}, {3}, {1, 2}, {1, 3}, {2, 3} and {1, 2, 3}. Cells with the value 1 are dark; "
       "each column has four dark cells.")


@figure("d4-drnd-pairwise", size=(FULL, 2.6), alt=ALT)
def pairwise(c):
    for r in range(8):
        y = 7 - r
        c.label((-0.1, y + 0.5), "".join(map(str, ROWS[r])), pos="left", size="footnotesize")
        for k, s in enumerate(COLS):
            sq = [(k, y), (k + 1, y), (k + 1, y + 1), (k, y + 1)]
            if CELL[r, s]:
                c.region(sq, color="accent", k=0.15, edge="ink", width=0.4)
            else:
                c.polygon(sq, color="muted", width=0.4)
    for k, s in enumerate(COLS):
        c.label((k + 0.5, 8.1), r"\{" + ", ".join(map(str, s)) + r"\}", pos="above", size="scriptsize")
    c.label((-0.1, 8.1), r"B_1 B_2 B_3", pos="above left", size="scriptsize")
