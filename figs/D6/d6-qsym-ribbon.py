"""D6, Chapter 5, fig:qsym-ribbon. The ribbon of the composition (2, 1, 3) and one standard filling.

The ribbon of alpha has rows of lengths alpha_k, ..., alpha_1 from the top down, and two rows next to each other share
one column. The program builds the ribbon of (2, 1, 3), checks that it is the skew shape (4, 2, 2)/(1, 1), reads the
cells from the lower left to the upper right, checks that a step up happens after the cells 2 and 3 of the reading,
fills the cells with 3 5 2 1 4 6 in the order of the reading, and checks that the filling is standard and that the
word 352146 has descent set {2, 3} = D(2, 1, 3).
"""

from mhb.figlib import FULL, figure

ALPHA = (2, 1, 3)
K = len(ALPHA)
CELLS, col = [], 0
for i, a in enumerate(ALPHA):
    row = K - 1 - i
    CELLS += [(row, col + j) for j in range(a)]
    col += a - 1
LAM = [max(j for r, j in CELLS if r == i) + 1 for i in range(K)]
MU = [min(j for r, j in CELLS if r == i) for i in range(K)]
assert LAM == [4, 2, 2] and MU == [1, 1, 0]
UP = [k + 1 for k in range(len(CELLS) - 1) if CELLS[k + 1][0] < CELLS[k][0]]
assert UP == [2, 3]
WORD = [3, 5, 2, 1, 4, 6]
FILL = dict(zip(CELLS, WORD))
assert all(FILL[(i, j)] < FILL[(i, j + 1)] for (i, j) in FILL if (i, j + 1) in FILL)
assert all(FILL[(i, j)] < FILL[(i + 1, j)] for (i, j) in FILL if (i + 1, j) in FILL)
assert [k + 1 for k in range(5) if WORD[k] > WORD[k + 1]] == [2, 3]

B = 0.36
SHIFT = 4 * B + 0.8

ALT = ("Two copies of the ribbon of (2, 1, 3): a row of 3 cells on top, one cell below its first cell, and a row of "
       "2 cells at the bottom whose second cell is under that cell. Left: the cells hold 1 4 6 in the top row, 2 in "
       "the middle row and 3 5 in the bottom row. Right: arrows join the centers of the cells in reading order, from "
       "the lower left cell to the upper right cell: right, up, up, right, right.")


def centre(x0, cell):
    i, j = cell
    return (x0 + j * B + B / 2, -i * B - B / 2)


@figure("d6-qsym-ribbon", size=(FULL, 1.5), alt=ALT)
def ribbon(c):
    for x0 in (0.0, SHIFT):
        for (i, j) in CELLS:
            x, y = x0 + j * B, -i * B
            c.polygon([(x, y), (x + B, y), (x + B, y - B), (x, y - B)], width=0.6)
    for cell, v in FILL.items():
        c.label(centre(0.0, cell), str(v), pos="center", size="small")
    for k in range(len(CELLS) - 1):
        p, q = centre(SHIFT, CELLS[k]), centre(SHIFT, CELLS[k + 1])
        c.point(p, r=1.5)
        c.arrow((p[0] + 0.2 * (q[0] - p[0]), p[1] + 0.2 * (q[1] - p[1])),
                (p[0] + 0.8 * (q[0] - p[0]), p[1] + 0.8 * (q[1] - p[1])), width=0.6, color="accent")
    c.point(centre(SHIFT, CELLS[-1]), r=1.5)
