"""D11, Chapter 8, fig:tile-tromino. The induction for L-trominoes on a board of 2^n by 2^n squares less one square.

Left: the 8 by 8 board cut into four quarters of 4 by 4. The removed square lies in the upper left quarter, and one
L-tromino covers the three centre squares of the other quarters. Now each quarter misses one square. Right: the
tiling that the induction builds, with the same removed square. The method: the program carries out the induction,
checks that every tile is an L-tromino and that the tiles cover the board less the square, and that the first tile it
places is the one in the centre. It checks the same for each of the 64 squares as the removed square.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import draw_tiles, is_tiling, orientations, shape_key, square  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

N = 8
HOLE = (1, 6)
L_SHAPES = orientations([(0, 0), (1, 0), (0, 1)])
assert len(L_SHAPES) == 4


def tromino_tiling(x0, y0, size, hole):
    """The L-trominoes of the square [x0, x0 + size) by [y0, y0 + size) less the cell hole, by the induction."""
    if size == 1:
        return []
    h = size // 2
    centre, tiles, sub = [], [], []
    for dx in (0, 1):
        for dy in (0, 1):
            qx, qy = x0 + dx * h, y0 + dy * h
            if qx <= hole[0] < qx + h and qy <= hole[1] < qy + h:
                sub.append((qx, qy, hole))
            else:
                c = (x0 + h - 1 + dx, y0 + h - 1 + dy)  # the centre square of this quarter
                centre.append(c)
                sub.append((qx, qy, c))
    tiles.append(centre)
    for qx, qy, hl in sub:
        tiles += tromino_tiling(qx, qy, h, hl)
    return tiles


TILES = tromino_tiling(0, 0, N, HOLE)
BOARD = [(x, y) for x in range(N) for y in range(N)]
assert len(TILES) == 21 and is_tiling(TILES, [p for p in BOARD if p != HOLE])
assert all(shape_key(t) in L_SHAPES for t in TILES)
assert sorted(TILES[0]) == [(3, 3), (4, 3), (4, 4)]
for hole in BOARD:
    ts = tromino_tiling(0, 0, N, hole)
    assert is_tiling(ts, [p for p in BOARD if p != hole]) and all(shape_key(t) in L_SHAPES for t in ts)

S = 0.27
ALT = ("Two eight by eight boards with one square removed in the upper left quarter, marked with a cross. Left: "
       "heavy lines cut the board into four quarters of four by four, and one L-tromino of three squares sits at "
       "the centre, with one square in each quarter that does not hold the removed square. Right: the whole board "
       "less the square, tiled by 21 L-trominoes; the centre tromino is shaded.")


def cross(c, cell):
    x, y = cell[0] * S, cell[1] * S
    c.segment((x + 0.05, y + 0.05), (x + S - 0.05, y + S - 0.05), color="ink", width=0.9)
    c.segment((x + 0.05, y + S - 0.05), (x + S - 0.05, y + 0.05), color="ink", width=0.9)


@figure("d11-tile-tromino", size=(FULL, 2.4), panels=2, alt=ALT)
def tromino(left, right):
    for p in BOARD:
        square(left, 0, 0, p, S, fill=tint("accent", 0.55) if p in TILES[0] else None, color="light")
    draw_tiles(left, 0, 0, [TILES[0]], S, fill=lambda k, p: tint("accent", 0.55), width=1.1)
    left.segment((0, 4 * S), (N * S, 4 * S), color="ink", width=1.4)
    left.segment((4 * S, 0), (4 * S, N * S), color="ink", width=1.4)
    left.polygon([(0, 0), (N * S, 0), (N * S, N * S), (0, N * S)], color="ink", width=1.4)
    cross(left, HOLE)
    draw_tiles(right, 0, 0, TILES, S, fill=lambda k, p: tint("accent", 0.55) if k == 0 else "white", width=1.1)
    right.polygon([(0, 0), (N * S, 0), (N * S, N * S), (0, N * S)], color="ink", width=1.1)
    cross(right, HOLE)
