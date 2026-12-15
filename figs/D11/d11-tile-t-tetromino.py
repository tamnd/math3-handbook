"""D11, Chapter 8, fig:tile-t-tetromino. T-tetrominoes on a chessboard.

Left: the four positions of the T-tetromino, each placed on the chessboard colouring; each covers three squares of
one colour and one of the other. Right: a tiling of the 4 by 4 board by four T-tetrominoes, two with three dark
squares and two with three light squares. The method: the program lists the orientations of the T, searches all
tilings of the 4 by 4 board (there are 2), and checks the colour counts of the tiles of the first one.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import draw_tiles, is_tiling, orientations  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

T_SHAPES = sorted(orientations([(0, 0), (1, 0), (2, 0), (1, 1)]))
assert len(T_SHAPES) == 4


def tilings(region, shapes):
    out = []

    def go(free, acc):
        if not free:
            out.append(acc)
            return
        p = min(free)
        for sh in shapes:
            a = min(sh)
            cells = [(p[0] + x - a[0], p[1] + y - a[1]) for x, y in sh]
            if all(q in free for q in cells):
                go(free - set(cells), acc + [cells])

    go(frozenset(region), [])
    return out


def dark(p):
    return (p[0] + p[1]) % 2 == 0


BOARD = [(x, y) for x in range(4) for y in range(4)]
ALL = tilings(BOARD, T_SHAPES)
assert len(ALL) == 2
TILES = ALL[0]
assert is_tiling(TILES, BOARD)
KIND = [sum(dark(p) for p in t) for t in TILES]
assert sorted(KIND) == [1, 1, 3, 3]
PLACED = [[(x + 4 * k, y) for x, y in sh] for k, sh in enumerate(T_SHAPES)]
assert all(sum(dark(p) for p in t) in (1, 3) for t in PLACED)

S = 0.3
ALT = ("Left: the four positions of the T-tetromino in a row, on a chessboard pattern; each covers three squares "
       "of one colour and one square of the other. Right: a four by four chessboard tiled by four T-tetrominoes. "
       "Two of them cover three dark squares, two cover three light squares, and each is marked with its number "
       "of dark squares in its middle square.")


def shade(k, p):
    return tint("accent", 0.55) if dark(p) else "white"


@figure("d11-tile-t-tetromino", size=(FULL, 1.6), panels=2, alt=ALT)
def tetromino(left, right):
    s = 0.2
    draw_tiles(left, 0, 0, PLACED, s, fill=shade, width=1.1)
    for k, t in enumerate(PLACED):
        left.label(((4 * k + 1.5) * s, -0.05), rf"{sum(dark(p) for p in t)} + {4 - sum(dark(p) for p in t)}",
                   pos="below", size="scriptsize")
    draw_tiles(right, 0, 0, TILES, S, fill=shade, width=1.3)
    for t, kd in zip(TILES, KIND):
        mid = [p for p in t if sum(abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1 for q in t) == 3]
        assert len(mid) == 1
        right.label(((mid[0][0] + 0.5) * S, (mid[0][1] + 0.5) * S), str(kd), pos="center", size="footnotesize")
