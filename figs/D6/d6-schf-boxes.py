"""D6, Chapter 4, fig:schf-boxes. A plane partition in the 2 x 2 x 2 box and the tableau of the bijection.

The program turns the array 2 1 | 1 0 by 180 degrees, adds i to each entry of row i, and checks that the result
1 2 | 3 4 is a tableau of shape (2, 2) with entries at most 4 whose entries minus 1 sum to 4 + 2. It draws the pile of
cubes in an isometric view, back to front.
"""

from math import sqrt

from mhb.figlib import FULL, figure, style, tint

A = B_ = C = 2
PI = [[2, 1], [1, 0]]
ROT = [row[::-1] for row in PI[::-1]]
T = [[v + i + 1 for v in row] for i, row in enumerate(ROT)]
assert T == [[1, 2], [3, 4]]
assert all(T[i][j] <= T[i][j + 1] for i in range(2) for j in range(1))
assert all(T[0][j] < T[1][j] for j in range(2)) and max(map(max, T)) <= A + C
assert sum(v - 1 for row in T for v in row) == sum(map(sum, PI)) + 2
assert all(PI[i][j] >= PI[i][j + 1] for i in range(2) for j in range(1))
assert all(PI[i][j] >= PI[i + 1][j] for i in range(1) for j in range(2))

S = 0.42
CS, SN = sqrt(3) / 2 * S, 0.5 * S


def P(x, y, z):
    """x runs along the rows of the floor (toward the lower left), y along the columns (toward the lower right)."""
    return ((y - x) * CS, -(x + y) * SN + z * S)


CUBES = sorted(((i, j, k) for i in range(A) for j in range(B_) for k in range(PI[i][j])), key=sum)
assert len(CUBES) == 4

ALT = ("Left: the outline of a cube box, with a pile of 4 cubes in its back corner: two cubes on the back square, "
       "where the lower one is hidden, one on each of the two squares next to it, none on the front square. Right: a 2 by 2 tableau with rows 1 2 "
       "and 3 4. An arrow goes from the pile to the tableau, and the words turn and add i to row i stand above the "
       "arrow.")

TB = 0.34
TX = 3.4


@figure("d6-schf-boxes", size=(FULL, 1.9), alt=ALT)
def boxes(c):
    hexagon = [P(2, 0, 0), P(2, 2, 0), P(0, 2, 0), P(0, 2, 2), P(0, 0, 2), P(2, 0, 2)]
    c.polygon(hexagon, color="muted", width=style.CONSTR)
    for q in (P(2, 0, 0), P(0, 2, 0), P(0, 0, 2)):
        c.segment(P(0, 0, 0), q, color="muted", width=style.CONSTR)
    for (i, j, k) in CUBES:
        top = [P(i, j, k + 1), P(i + 1, j, k + 1), P(i + 1, j + 1, k + 1), P(i, j + 1, k + 1)]
        left = [P(i + 1, j, k), P(i + 1, j + 1, k), P(i + 1, j + 1, k + 1), P(i + 1, j, k + 1)]
        right = [P(i, j + 1, k), P(i + 1, j + 1, k), P(i + 1, j + 1, k + 1), P(i, j + 1, k + 1)]
        c.polygon(top, fill=tint("accent", 0.75), width=0.6)
        c.polygon(left, fill=tint("accent", 0.45), width=0.6)
        c.polygon(right, fill=tint("accent", 0.25), width=0.6)
    y0 = 0.1
    for i in range(2):
        for j in range(2):
            x, y = TX + j * TB, y0 - i * TB
            c.polygon([(x, y), (x + TB, y), (x + TB, y - TB), (x, y - TB)], width=0.6)
            c.label((x + TB / 2, y - TB / 2), str(T[i][j]), pos="center", size="small")
    ya = y0 - TB
    c.arrow((1.15, ya), (TX - 0.2, ya), width=style.VECTOR)
    c.text(((1.15 + TX - 0.2) / 2, ya + 0.2), "turn and add $i$ to row $i$", pos="center", size="small")
