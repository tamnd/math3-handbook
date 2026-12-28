"""A15, Chapter 10, fig:onan-opening. Two permutations of a board with 25 cells.

The program checks that the left map is a permutation of the rows with one cycle of three rows, that the right map is a
permutation of the plane over the field with 5 elements, and that it fixes exactly the points of the bottom row."""

from mhb.figlib import figure

ROW = {0: 0, 1: 2, 2: 4, 3: 3, 4: 1}  # the permutation of the rows
CELLS = [(x, y) for x in range(5) for y in range(5)]


def left(p):
    return p[0], ROW[p[1]]


def right(p):
    return (p[0] + p[1]) % 5, p[1]


assert sorted(map(left, CELLS)) == CELLS and sorted(map(right, CELLS)) == CELLS
assert [y for y in range(5) if ROW[y] == y] == [0, 3] and ROW[ROW[ROW[1]]] == 1
assert [p for p in CELLS if right(p) == p] == [(x, 0) for x in range(5)]

ALT = ("Two boards with five rows and five columns, each cell with a dot. Left: in every column three arrows form a cycle: "
       "from the second row from below to the third, from the third to the top row, and from the top row back to the second. "
       "The arrows of the first column are thick. The bottom row and the fourth row do not move. Right: arrows from the dots "
       "of the middle column go to the right by 1, 2, 3 and 4 cells in the four rows above the bottom row. The last two "
       "leave the board and enter again on the left side.")


def board(c):
    for k in range(6):
        c.segment((-0.5, k - 0.5), (4.5, k - 0.5), color="muted", width=0.5)
        c.segment((k - 0.5, -0.5), (k - 0.5, 4.5), color="muted", width=0.5)


def bow(x, y, z, side):
    """An arc from (x, y) to (x, z) that bends to one side, short of the dots."""
    d = 0.16 if z > y else -0.16
    out = []
    for i in range(25):
        s = i / 24
        out.append((x + side * 4 * s * (1 - s) * 0.3, y + d + s * (z - y - 2 * d)))
    return out


@figure("a15-onan-opening", size=(5.08, 2.45), panels=2, alt=ALT)
def opening(a, b):
    for c in (a, b):
        c.view(-1.05, 5.1, -0.6, 4.6)
        board(c)
    for x in range(5):
        hot = x == 0
        for y in (1, 2, 4):
            z = ROW[y]
            a.path(bow(x, y, z, 1 if z > y else -1), color="accent" if hot else "ink", width=1.5 if hot else 0.6, arrow="->")
    for c in (a, b):
        for p in CELLS:
            c.point(p, r=1.5)
    a.caption, b.caption = r"$(i, j) \mapsto (a(i), j)$", r"$(x, y) \mapsto (x + y, y)$"
    for y in range(1, 5):
        q = right((2, y))
        if 2 + y <= 4:
            b.path([(2.14, y), (q[0] - 0.14, y)], color="accent", width=1.2, arrow="->")
        else:
            b.path([(2.14, y), (5.0, y)], color="accent", width=1.2, arrow="->")
            b.path([(-1.0, y), (q[0] - 0.14, y)], color="accent", width=1.2, arrow="->")
