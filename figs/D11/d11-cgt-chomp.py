"""D11, Chapter 12, fig:cgt-chomp. Chomp on a board of 4 rows and 7 columns, and the stealing argument.

The cell (x, y) has column x from the left and row y from the bottom, from 0; the cell (0, 0) is poisoned. A move at
(x, y) removes every cell (x', y') with x' >= x and y' >= y. Left: the move at (3, 1) removes the shaded block.
Middle: the first move takes only the corner cell (6, 3). Right: whatever the reply, here at (3, 1), the board after
it is a board that the first player could have made with the reply as the first move, since the corner cell lies in
every block. The method: the program applies the moves to sets of cells and checks that the boards agree, and checks
that the corner lies in the block of every move.
"""

from mhb.figlib import FULL, figure, tint

W, H = 7, 4
BOARD = {(x, y) for x in range(W) for y in range(H)}


def bite(b, m):
    return {(x, y) for (x, y) in b if not (x >= m[0] and y >= m[1])}


CORNER = (W - 1, H - 1)
REPLY = (3, 1)
assert bite(bite(BOARD, CORNER), REPLY) == bite(BOARD, REPLY)
assert all(CORNER not in bite(BOARD, m) for m in BOARD)

ALT = ("Three boards of 4 rows and 7 columns with a cross in the bottom left cell. Left: the block of cells from column "
       "4 and row 2 up to the top right corner is shaded. Middle: only the top right cell is shaded. Right: the top "
       "right cell is hatched as already gone, and the same block as on the left is shaded.")


def draw(c, gone_first, gone_now):
    s = 0.34
    for (x, y) in BOARD:
        f = tint("ink", 0.55) if (x, y) in gone_first else (tint("accent", 0.5) if (x, y) in gone_now else None)
        c.polygon([(x * s, y * s), ((x + 1) * s, y * s), ((x + 1) * s, (y + 1) * s), (x * s, (y + 1) * s)],
                  color="ink", width=0.5, fill=f)
    c.segment((0.06, 0.06), (s - 0.06, s - 0.06), color="ink", width=0.8)
    c.segment((0.06, s - 0.06), (s - 0.06, 0.06), color="ink", width=0.8)


@figure("d11-cgt-chomp", size=(FULL, 1.3), panels=3, alt=ALT)
def chomp(left, middle, right):
    draw(left, set(), BOARD - bite(BOARD, REPLY))
    draw(middle, set(), {CORNER})
    draw(right, {CORNER}, BOARD - bite(BOARD, REPLY) - {CORNER})
