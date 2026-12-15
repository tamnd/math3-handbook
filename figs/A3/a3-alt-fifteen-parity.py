"""A3, Chapter 6, fig:alt-fifteen-parity. The path of the blank and the parity of the tiles.

Left: the board is coloured like a chess board. Each slide moves the blank to a neighbouring cell, of the other
colour. The blank walks the closed path PATH from its home cell 15 (cells 0 to 15 row by row) and back; the program
checks that the path is closed, that each step goes to a neighbour, and that its length is even, as it must be for a
closed walk on a chess board. Right: the blank goes once round a 2 by 2 block, with the moves U L D R from the
bottom right cell of the block. The program checks that the three tiles of the block turn as a 3-cycle.
"""

from mhb.figlib import FULL, figure, tint

PATH = [15, 11, 7, 6, 5, 9, 13, 14, 15]
assert PATH[0] == PATH[-1] == 15 and (len(PATH) - 1) % 2 == 0
assert all(abs(a // 4 - b // 4) + abs(a % 4 - b % 4) == 1 for a, b in zip(PATH, PATH[1:]))

STEP = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
grid = [["a", "b"], ["c", None]]                  # a 2 by 2 block; the blank (None) starts at the bottom right
r, c_ = 1, 1
for m in "ULDR":
    nr, nc = r + STEP[m][0], c_ + STEP[m][1]
    grid[r][c_], grid[nr][nc] = grid[nr][nc], grid[r][c_]
    r, c_ = nr, nc
assert (r, c_) == (1, 1) and grid == [["c", "a"], ["b", None]]

ALT = ("Left: a 4 by 4 board coloured like a chess board, with a closed path drawn from the bottom right cell up two "
       "cells, left two cells, down two cells and right two cells back home; the path has 8 steps. Right: a 2 by 2 "
       "block before and after the blank goes once round it; the tiles a, b, c in the cells top left, top right and "
       "bottom left end as c, a, b.")


def board(c):
    s = 0.45
    for cell in range(16):
        r, col = divmod(cell, 4)
        x, y = col * s, (3 - r) * s
        dark = (r + col) % 2 == 1
        c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=tint("muted", 0.75) if dark else "white",
                  color="muted", width=0.4)
    return s


@figure("a3-alt-fifteen-parity", size=(FULL * 0.85, 1.8), panels=2, ratios=(1.0, 1.3), alt=ALT)
def parity(a, b):
    s = board(a)
    pts = [((p % 4 + 0.5) * s, (3 - p // 4 + 0.5) * s) for p in PATH]
    a.path(pts, color="series1", width=1.2, arrow="->")
    a.point(pts[0], color="series1", r=2.4)
    a.caption = "8 slides, back home"
    t = 0.45
    for k, g in enumerate([[["a", "b"], ["c", None]], grid]):
        x0 = k * 1.5
        for r in range(2):
            for col in range(2):
                x, y = x0 + col * t, (1 - r) * t
                lab = g[r][col]
                b.polygon([(x, y), (x + t, y), (x + t, y + t), (x, y + t)],
                          fill=tint("series2", 0.85) if lab else "white", color="muted", width=0.5)
                if lab:
                    b.label((x + t / 2, y + t / 2), lab, pos="center", size="footnotesize")
    b.arrow((2 * t + 0.12, t), (1.5 - 0.12, t), color="ink")
    b.text(((2 * t + 1.5) / 2, t + 0.08), "U L D R", pos="above", size="scriptsize")
    b.caption = "one loop: a 3-cycle"
