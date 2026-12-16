"""D2, Chapter 5, fig:ptid-sylvester. Sylvester's map on 7 + 5 + 5 + 3 + 1 + 1, a partition of 22 into odd parts.

Each odd part 2m + 1 is a row centred on the column 0. The angles alternate: angle 2t + 1 is the column t from the row t
down, with the cells of the row t to its right; angle 2t + 2 is the column -(t + 1) from the row t down, with the
cells of the row t to its left. The method: the program assigns each cell to its angle, checks that the angles cover
the diagram once, and that their sizes 9, 6, 4, 2, 1 agree with the recursive form of the map in the text, which
gives distinct parts with as many runs (9; 6; 4; 2, 1) as there are different odd parts (7, 5, 3, 1).
"""

from mhb.figlib import FULL, figure, style, tint

LAM = [7, 5, 5, 3, 1, 1]
CELLS = [(i, j) for i, a in enumerate(LAM) for j in range(-(a // 2), a // 2 + 1)]


def angle(i, j):
    """The number, from 0, of the angle that holds the cell in the row i and the column j."""
    for t in range(len(LAM)):
        if (j == t and i >= t) or (i == t and j > t):
            return 2 * t
        if (j == -(t + 1) and i >= t) or (i == t and j < -(t + 1)):
            return 2 * t + 1
    raise ValueError((i, j))


def sylvester(lam):
    out = []
    while lam:
        m, l3 = (lam[0] - 1) // 2, sum(1 for a in lam if a >= 3)
        out.append(len(lam) + m)
        if m == 0:
            break
        out.append(l3 + m - 1)
        lam = [a - 2 for a in lam[1:l3]]
    return out


SIZES = [sum(1 for (i, j) in CELLS if angle(i, j) == t) for t in range(5)]
assert SIZES == sylvester(LAM) == [9, 6, 4, 2, 1] and sum(SIZES) == sum(LAM) == 22
assert all(angle(i, j) < 5 for (i, j) in CELLS)
COLS = ["series1", "series2", "series3", "series4", "series5"]

ALT = ("Left: the odd parts 7, 5, 5, 3, 1, 1 drawn as rows of squares centred on one column. The squares are coloured "
       "in five angles: the centre column with the right half of the top row (9 squares), the column to its left "
       "with the rest of the top row (6), then two smaller angles of 4 and 2 squares, and one square. Right: rows of "
       "9, 6, 4, 2 and 1 squares in the same five colours.")


def square(c, x, y, fill):
    c.polygon([(x, y), (x + 1, y), (x + 1, y - 1), (x, y - 1)], fill=fill, color="ink", width=style.CTRL)


@figure("d2-ptid-sylvester", size=(FULL, 2.0), alt=ALT)
def sylvester_fig(c):
    for (i, j) in CELLS:
        square(c, j, -i, tint(COLS[angle(i, j)], 0.45))
    c.label((0.5, 0.6), r"7 + 5 + 5 + 3 + 1 + 1", pos="center", size="footnotesize")
    c.arrow((5.2, -3), (7.8, -3), color="ink")
    for t, d in enumerate(SIZES):
        for x in range(d):
            square(c, 9 + x, -t * 1.25, tint(COLS[t], 0.45))
    c.label((13.5, 0.6), r"9 + 6 + 4 + 2 + 1", pos="center", size="footnotesize")
