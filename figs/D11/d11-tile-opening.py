"""D11, Chapter 8, fig:tile-opening. The chessboard with two opposite corners removed, and three dominoes on it.

The board has 62 squares, 30 dark and 32 light, since both removed corners are dark. Each domino covers one dark and
one light square, so 31 dominoes would cover 31 of each, and the board cannot be tiled. The method: the program builds
the board, counts the two colours, and checks that each drawn domino lies on the board and covers two colours.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import square  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

N = 8
GONE = [(0, 0), (7, 7)]
BOARD = [(x, y) for x in range(N) for y in range(N) if (x, y) not in GONE]


def dark(cell):
    return (cell[0] + cell[1]) % 2 == 0


assert len(BOARD) == 62
assert sum(dark(p) for p in BOARD) == 30 and sum(not dark(p) for p in BOARD) == 32
DOMINOES = [[(1, 0), (2, 0)], [(0, 1), (0, 2)], [(4, 4), (4, 5)]]
for d in DOMINOES:
    assert all(p in BOARD for p in d) and dark(d[0]) != dark(d[1])

S = 0.27
ALT = ("An eight by eight chessboard with the lower left and the upper right corner squares removed and crossed out. "
       "Both removed squares are dark. Three dominoes lie on the board, and each covers one dark and one light "
       "square. Beside the board: 30 dark squares and 32 light squares.")


@figure("d11-tile-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    for p in BOARD:
        square(c, 0, 0, p, S, fill=tint("accent", 0.55) if dark(p) else "white", color="muted")
    for (x, y) in GONE:
        square(c, 0, 0, (x, y), S, color="muted", width=0.4)
        c.segment((x * S + 0.04, y * S + 0.04), ((x + 1) * S - 0.04, (y + 1) * S - 0.04), color="ink", width=0.8)
        c.segment((x * S + 0.04, (y + 1) * S - 0.04), ((x + 1) * S - 0.04, y * S + 0.04), color="ink", width=0.8)
    for d in DOMINOES:
        xs = [p[0] for p in d]
        ys = [p[1] for p in d]
        c.rounded_rect(min(xs) * S + 0.03, min(ys) * S + 0.03, (max(xs) + 1) * S - 0.03, (max(ys) + 1) * S - 0.03,
                       0.05, color="ink", width=1.4)
    c.text((N * S + 0.35, 5.2 * S), "62 squares", pos="right", size="small")
    c.text((N * S + 0.35, 4.2 * S), "30 dark, 32 light", pos="right", size="small")
    c.text((N * S + 0.35, 3.2 * S), "each domino: one of each", pos="right", size="small")
