"""S7, Chapter 4, fig:symm-game. The game Mirror pictures in play. Player 1 shades squares on the left of the line,
one at a time (numbered 1 to 5); after each one, Player 2 shades its mirror square on the right with the same
number. Player 2 got move 4 wrong: the square marked with a cross is not the mirror square, and the dashed square
shows the right place.

Method: the line is x = 4 on an 8 by 6 grid, so (i, j) goes to (7 - i, j); an assert checks that the four good copies
are mirror squares and that the wrong one is not.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import LIGHT, SHADE, cells, grid, kid, mirror  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

NX, NY = 8, 6
MOVES = [(3, 4), (1, 2), (2, 0), (0, 5), (2, 3)]
REPLY = [(4, 4), (6, 2), (5, 0), (6, 5), (5, 3)]       # move 4 is wrong: the mirror of (0, 5) is (7, 5)
for k, (m, r) in enumerate(zip(MOVES, REPLY)):
    assert ((NX - 1 - m[0], m[1]) == r) == (k != 3)
RIGHT = (NX - 1 - MOVES[3][0], MOVES[3][1])


@figure("s7-symm-game", size=(WIDE, 2.0), alt="An 8 by 6 grid with a line of symmetry down the middle. Five numbered squares on the left and five numbered squares on the right. The square numbered 4 on the right has a cross because it is one square away from the mirror place, which is drawn dashed.")
def symm_game(c):
    kid(c, "normalsize")
    cells(c, MOVES, fill=SHADE)
    cells(c, REPLY, fill=LIGHT)
    grid(c, 0, 0, NX, NY)
    c.polygon([(RIGHT[0], RIGHT[1]), (RIGHT[0] + 1, RIGHT[1]), (RIGHT[0] + 1, RIGHT[1] + 1), (RIGHT[0], RIGHT[1] + 1)],
              fill=None, color="accent", width=1.3, dash="dashed")
    mirror(c, (4, -0.4), (4, NY + 0.4))
    for k, (m, r) in enumerate(zip(MOVES, REPLY)):
        c.text((m[0] + 0.5, m[1] + 0.5), str(k + 1), size="normalsize")
        c.text((r[0] + 0.5, r[1] + 0.5), str(k + 1), size="normalsize")
    x, y = REPLY[3]
    c.segment((x + 0.1, y + 0.1), (x + 0.9, y + 0.9), color="ink", width=0.8)
    c.segment((x + 0.1, y + 0.9), (x + 0.9, y + 0.1), color="ink", width=0.8)
    c.text((2, -0.75), "Player 1", size="normalsize")
    c.text((6, -0.75), "Player 2", size="normalsize")
