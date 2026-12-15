"""S4, Chapter 9, fig:prime-game. The board of the game "Prime catch": the 36 numbers that two dice can make, with
the first die as the tens digit and the second die as the ones digit. Two dice show 3 and 1, so the player can make
13 or 31.

Method: the board is every number 10a + b with a and b from 1 to 6; the code checks that both 13 and 31 are prime and
that the board holds 8 primes: 11, 13, 23, 31, 41, 43, 53 and 61.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_prime import is_prime  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import die, kid  # noqa: E402

BOARD = [[10 * a + b for b in range(1, 7)] for a in range(1, 7)]
assert [n for row in BOARD for n in row if is_prime(n)] == [11, 13, 23, 31, 41, 43, 53, 61]
assert is_prime(13) and is_prime(31)
CELL = 0.62


@figure("s4-prime-game", size=(WIDE, 2.6), alt="A board of 6 rows of 6 numbers: 11 to 16, 21 to 26, 31 to 36, 41 to 46, 51 to 56 and 61 to 66. Next to it two dice show 3 and 1.")
def game(c):
    kid(c, "normalsize")
    for i, row in enumerate(BOARD):
        for j, n in enumerate(row):
            x, y = j * CELL, -i * CELL
            c.polygon([(x, y - CELL), (x + CELL, y - CELL), (x + CELL, y), (x, y)], color="ink", width=0.5)
            c.label((x + CELL / 2, y - CELL / 2), str(n), pos="center", size="footnotesize")
    c.polygon([(0, -6 * CELL), (6 * CELL, -6 * CELL), (6 * CELL, 0), (0, 0)], color="ink", width=0.8)
    die(c, 3, at=(6 * CELL + 1.2, -1.4), size=0.9)
    die(c, 1, at=(6 * CELL + 2.4, -1.4), size=0.9)
    c.text((6 * CELL + 1.8, -2.5), "13 or 31?", size="normalsize")
