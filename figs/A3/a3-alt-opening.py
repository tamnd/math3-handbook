"""A3, Chapter 6, fig:alt-opening. Two positions of the fifteen puzzle, one that the slides reach and one that they do not.

The cells of the 4 by 4 board are numbered 0 to 15 row by row, and the blank starts in cell 15, at the bottom right.
The left board is the position after the blank walks the closed path in MOVES, which ends where it began. The program
makes the moves, checks that the blank is home and that the tiles form an even permutation. The right board is the
solved board with the tiles 14 and 15 exchanged, an odd permutation of the tiles with the blank home, which Section
6.4 shows that no sequence of slides reaches.
"""

from mhb.figlib import FULL, figure, tint

MOVES = "UULLLURRRDDLULDDRR"
STEP = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}


def play(moves):
    board = list(range(1, 16)) + [0]          # board[cell] is the tile in the cell, 0 for the blank
    b = 15
    for m in moves:
        r, c = b // 4 + STEP[m][0], b % 4 + STEP[m][1]
        assert 0 <= r < 4 and 0 <= c < 4
        n = 4 * r + c
        board[b], board[n] = board[n], board[b]
        b = n
    return board, b


def parity(tiles):
    return sum(1 for i in range(len(tiles)) for j in range(i + 1, len(tiles)) if tiles[i] > tiles[j]) % 2


LEFT, home = play(MOVES)
assert home == 15 and LEFT[15] == 0 and parity(LEFT[:15]) == 0
RIGHT = list(range(1, 14)) + [15, 14, 0]
assert parity(RIGHT[:15]) == 1

ALT = ("Two 4 by 4 boards of numbered tiles with the empty cell at the bottom right. The left board shows the tiles "
       "1 to 15 mixed up, a position that the slides reach. The right board shows the tiles in order except that 14 "
       "and 15 are exchanged; these two tiles are coloured, and this position cannot be reached.")


def draw(c, board, hot):
    s = 0.5
    c.rounded_rect(-0.06, -0.06, 4 * s + 0.06, 4 * s + 0.06, 0.08, color="ink", width=0.9)
    for cell, t in enumerate(board):
        r, col = divmod(cell, 4)
        x, y = col * s, (3 - r) * s
        if t == 0:
            continue
        colour = "series2" if t in hot else "series1"
        c.rounded_rect(x + 0.03, y + 0.03, x + s - 0.03, y + s - 0.03, 0.05, color=colour, width=0.6,
                       fill=tint(colour, 0.85))
        c.label((x + s / 2, y + s / 2), str(t), pos="center", size="footnotesize")


@figure("a3-alt-opening", size=(FULL * 0.8, 1.9), panels=2, alt=ALT)
def opening(a, b):
    draw(a, LEFT, set())
    a.caption = "reachable"
    draw(b, RIGHT, {14, 15})
    b.caption = "not reachable"
