"""D15, Chapter 10, fig:cntg-karp-luby. The three sets of ex:cntg-kl-three on the 16 assignments of x_1, ..., x_4.

The formula is (x1 and x2) or (x3 and not x2) or (x3 and x4). The program lists the 16 assignments, puts each in the
cell given by its row x1 x2 and its column x3 x4, and checks that each set S_j has 4 elements and is a rectangle of
cells in the order of rows and columns that the figure uses, so that it can be outlined. It checks that the union has
9 elements, that W = 12 and p = 9/12, that the first index of each solution gives 4, 4 and 1 solutions to the three
clauses, and that the 3 pairs (a, j) with a in S_j but j not the first index all have j = 3.
"""

import itertools
from fractions import Fraction

from mhb.figlib import figure, style, tint

CLAUSES = [lambda x: x[0] and x[1], lambda x: x[2] and not x[1], lambda x: x[2] and x[3]]
ROWS = [(1, 1), (0, 1), (0, 0), (1, 0)]      # x1 x2, from the top
COLS = [(0, 0), (0, 1), (1, 1), (1, 0)]      # x3 x4, from the left

CELL = {}
for x in itertools.product((0, 1), repeat=4):
    CELL[(ROWS.index((x[0], x[1])), COLS.index((x[2], x[3])))] = x
assert len(CELL) == 16

SETS = [{rc for rc, x in CELL.items() if cl(x)} for cl in CLAUSES]
assert [len(s) for s in SETS] == [4, 4, 4]


def box(cells):
    rs = [r for r, _ in cells]
    cs = [c for _, c in cells]
    r0, r1, c0, c1 = min(rs), max(rs), min(cs), max(cs)
    assert (r1 - r0 + 1) * (c1 - c0 + 1) == len(cells)
    return r0, r1, c0, c1


BOXES = [box(s) for s in SETS]
UNION = set().union(*SETS)
assert len(UNION) == 9 and sum(len(s) for s in SETS) == 12 and Fraction(len(UNION), 12) == Fraction(3, 4)
FIRST = {rc: min(j for j in range(3) if rc in SETS[j]) for rc in UNION}
assert [sum(1 for v in FIRST.values() if v == j) for j in range(3)] == [4, 4, 1]
LATE = [(rc, j) for j in range(3) for rc in SETS[j] if FIRST[rc] != j]
assert len(LATE) == 3 and all(j == 2 for _, j in LATE)

COLOURS = ["series1", "series2", "series3"]
DASHES = ["solid", "dashed", "dotted"]

ALT = ("A square of 4 by 4 cells. The rows are labelled by the values of x1 x2, from the top 11, 01, 00, 10, and the "
       "columns by the values of x3 x4, from the left 00, 01, 11, 10. Three rectangles are outlined: S1 is the top "
       "row, S2 is the block of 2 by 2 cells at the bottom right, and S3 is the third column. Nine cells are shaded, "
       "the solutions, and each carries a number, the first clause that it satisfies: 1 in the four cells of the "
       "top row, 2 in the four cells of the block at the bottom right, and 3 in the one cell of the third column in "
       "the row 01. The cells of the third column in the rows 11, 00 and 10 lie in S3 but carry 1 or 2.")


def xy(r, col):
    return col, 3 - r


@figure("d15-cntg-karp-luby", size=(3.6, 2.7), alt=ALT)
def draw(c):
    for (r, col), x in CELL.items():
        x0, y0 = xy(r, col)
        sol = (r, col) in UNION
        c.polygon([(x0, y0), (x0 + 1, y0), (x0 + 1, y0 + 1), (x0, y0 + 1)],
                  fill=tint("muted", 0.85) if sol else None, color="light", width=style.CTRL)
        if sol:
            c.label((x0 + 0.5, y0 + 0.5), str(FIRST[(r, col)] + 1), pos="center", size="small")
    inset = [0.06, 0.12, 0.18]
    for j, (r0, r1, c0, c1) in enumerate(BOXES):
        d = inset[j]
        xa, ya = c0 + d, 3 - r1 + d
        xb, yb = c1 + 1 - d, 3 - r0 + 1 - d
        c.polygon([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], color=COLOURS[j], width=1.4, dash=DASHES[j])
    for r, (a, b) in enumerate(ROWS):
        c.label((0, 3 - r + 0.5), f"{a}{b}", pos="left", size="footnotesize", math=False, gap=3)
    for col, (a, b) in enumerate(COLS):
        c.label((col + 0.5, 4), f"{a}{b}", pos="above", size="footnotesize", math=False, gap=3)
    c.label((2, 4.4), r"x_3 x_4", pos="above", size="footnotesize")
    c.label((-0.55, 2), r"x_1 x_2", pos="left", size="footnotesize")
    c.label((4, 3.5), "S_1", pos="right", size="footnotesize", color=COLOURS[0], gap=4)
    c.label((4, 1.0), "S_2", pos="right", size="footnotesize", color=COLOURS[1], gap=4)
    c.label((2.5, 0), "S_3", pos="below", size="footnotesize", color=COLOURS[2], gap=3)
