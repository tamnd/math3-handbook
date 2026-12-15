"""D11, Chapter 8, fig:tile-gomory. The proof of Gomory's theorem on the 8 by 8 board.

A closed path visits every square of the board once: along the bottom row, then back and forth through columns 1 to 7,
and down column 0 to the start. Two squares of opposite colours are removed. The path falls into two pieces between
them, and each piece has an even number of squares, so it can be cut into dominoes along the path. The method: the
program builds the path and checks that it is closed, that each step joins two neighbouring squares and that it visits
all 64 squares. It then removes the squares (2, 1) and (5, 5), cuts the path, checks that both pieces have even length,
and checks that the dominoes tile the board without the two squares.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import draw_tiles, is_tiling, square  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

N = 8
CYCLE = [(x, 0) for x in range(N)]
for y in range(1, N):
    xs = range(N - 1, 0, -1) if y % 2 == 1 else range(1, N)
    CYCLE += [(x, y) for x in xs]
CYCLE += [(0, y) for y in range(N - 1, 0, -1)]
assert len(CYCLE) == 64 and len(set(CYCLE)) == 64
for k in range(64):
    (a, b), (p, q) = CYCLE[k], CYCLE[(k + 1) % 64]
    assert abs(a - p) + abs(b - q) == 1

GONE = [(2, 1), (5, 5)]
assert sum(GONE[0]) % 2 != sum(GONE[1]) % 2
i, j = sorted(CYCLE.index(g) for g in GONE)
PIECES = [CYCLE[i + 1:j], CYCLE[j + 1:] + CYCLE[:i]]
assert all(len(p) % 2 == 0 for p in PIECES)
TILES = [p[k:k + 2] for p in PIECES for k in range(0, len(p), 2)]
assert is_tiling(TILES, [p for p in CYCLE if p not in GONE]) and len(TILES) == 31


def dark(cell):
    return (cell[0] + cell[1]) % 2 == 0


S = 0.27
ALT = ("Two eight by eight chessboards. Left: a closed path through the centres of all 64 squares, along the bottom "
       "row, back and forth through the other rows, and down the first column. Two squares of opposite colours are "
       "removed and marked with a cross; they cut the path into two pieces of even length, drawn in two styles. "
       "Right: the board without the two squares, tiled by 31 dominoes cut from the two pieces of the path.")


def cross(c, x0, cell):
    x, y = x0 + cell[0] * S, cell[1] * S
    c.segment((x + 0.05, y + 0.05), (x + S - 0.05, y + S - 0.05), color="ink", width=0.9)
    c.segment((x + 0.05, y + S - 0.05), (x + S - 0.05, y + 0.05), color="ink", width=0.9)


@figure("d11-tile-gomory", size=(FULL, 2.4), panels=2, alt=ALT)
def gomory(left, right):
    for p in CYCLE:
        square(left, 0, 0, p, S, fill=tint("accent", 0.7) if dark(p) else "white", color="muted")
    centre = [((x + 0.5) * S, (y + 0.5) * S) for x, y in CYCLE]
    left.path([centre[k] for k in range(i + 1, j)], color="ink", width=1.2)
    left.path([centre[k % 64] for k in range(j + 1, 64 + i)], color="ink", width=1.2, dash="dashed")
    left.path([centre[i - 1], centre[i], centre[i + 1]], color="muted", width=0.5)
    left.path([centre[j - 1], centre[j], centre[j + 1]], color="muted", width=0.5)
    for g in GONE:
        square(left, 0, 0, g, S, fill="white", color="muted")
        cross(left, 0, g)
    for p in CYCLE:
        if p in GONE:
            square(right, 0, 0, p, S, fill="white", color="muted")
            cross(right, 0, p)
    draw_tiles(right, 0, 0, TILES, S, fill=lambda k, p: tint("accent", 0.7) if dark(p) else "white", width=1.1)
