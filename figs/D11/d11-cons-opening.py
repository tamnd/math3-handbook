"""D11, Chapter 11, fig:cons-opening. The rooks of IMO 2014, Problem 2: the bound and the construction.

Left: a peaceful placement of 10 rooks. The three consecutive rows that hold the rook of the first column are shaded.
The other nine columns split into three blocks of three, and the other two rooks of these rows meet at most two
blocks, so one block gives an empty 3 by 3 square (dark). Right: the placement of 9 rooks with the rook of row
3i + j in column 3j + i. Every 3 by 3 square holds a rook, and an empty 2 by 2 square is shaded. The method: the
program checks both placements, finds the empty block on the left, and tests every 3 by 3 and 2 by 2 square on the
right.
"""

from mhb.figlib import FULL, figure, tint

# left: column of the rook in each row, top row first, columns 0..9
LEFT = [6, 2, 9, 0, 4, 7, 1, 5, 3, 8]
N1 = len(LEFT)
assert sorted(LEFT) == list(range(N1))
R0 = LEFT.index(0) - 1  # rows R0, R0+1, R0+2 hold the rook of column 0
ROWS = range(R0, R0 + 3)
assert 0 in [LEFT[r] for r in ROWS] and R0 >= 0 and R0 + 3 <= N1
BLOCKS = [range(1 + 3 * b, 4 + 3 * b) for b in range(3)]
FREE = [b for b in range(3) if not any(LEFT[r] in BLOCKS[b] for r in ROWS)]
assert len(FREE) >= 1
FB = FREE[0]

M = 3
RIGHT = [0] * (M * M)
for i in range(M):
    for j in range(M):
        RIGHT[i * M + j] = j * M + i
N2 = len(RIGHT)
assert sorted(RIGHT) == list(range(N2))


def empty(cols, n, r, c, k):
    return not any(c <= cols[x] < c + k for x in range(r, r + k))


assert not any(empty(RIGHT, N2, r, c, 3) for r in range(N2 - 2) for c in range(N2 - 2))
E2 = [(r, c) for r in range(N2 - 1) for c in range(N2 - 1) if empty(RIGHT, N2, r, c, 2)]
assert E2
ER, EC = (3, 6) if (3, 6) in E2 else E2[0]

ALT = ("Two chessboards with one dot in each row and each column. Left: a 10 by 10 board. Three consecutive rows are "
       "shaded, and inside them a 3 by 3 square with no dot is darker. Right: a 9 by 9 board whose dots go down to "
       "the right in steps of three columns; a 2 by 2 square with no dot is shaded.")


def board(c, n, cols, x0, shade=()):
    for r in range(n):
        for k in range(n):
            y = n - 1 - r
            f = None
            for cells, t in shade:
                if (r, k) in cells:
                    f = tint("accent", t)
            c.polygon([(x0 + k, y), (x0 + k + 1, y), (x0 + k + 1, y + 1), (x0 + k, y + 1)], fill=f, color="light",
                      width=0.4)
    c.polygon([(x0, 0), (x0 + n, 0), (x0 + n, n), (x0, n)], color="ink", width=0.8)
    for r, k in enumerate(cols):
        c.point((x0 + k + 0.5, n - 1 - r + 0.5), r=2.4)


@figure("d11-cons-opening", size=(FULL, 2.3), panels=2, alt=ALT, ratios=(1.0, 0.9))
def opening(left, right):
    band = {(r, k) for r in ROWS for k in range(N1)}
    block = {(r, k) for r in ROWS for k in BLOCKS[FB]}
    board(left, N1, LEFT, 0, shade=[(band, 0.85), (block, 0.55)])
    for b in range(1, 3):
        x = 1 + 3 * b
        left.segment((x, N1 - R0), (x, N1 - R0 - 3), color="ink", width=0.6)
    left.segment((1, N1 - R0), (1, N1 - R0 - 3), color="ink", width=0.6)
    sq = {(r, k) for r in range(ER, ER + 2) for k in range(EC, EC + 2)}
    board(right, N2, RIGHT, 0, shade=[(sq, 0.6)])
    for t in range(1, M):
        right.segment((0, t * M), (N2, t * M), color="muted", width=0.6)
