"""D11, Chapter 8, fig:tile-strips. The colouring of a 6 by 6 board by (x + y) mod 4, and bars of 1 by 4.

Each bar of four squares in a row or a column covers one square of each colour. The board has 10 squares of colour 1
and 8 of colour 3, so bars cannot tile it. The right panel shows where the difference comes from: the 6 by 6 board is
a 4 by 6 strip, a 2 by 4 strip and a 2 by 2 corner. Both strips can be tiled by bars, and the corner holds two squares
of colour 1, one of colour 0 and one of colour 2, and none of colour 3. The method: the program counts the
colours on the board and on the three parts, and checks that each drawn bar has four different colours.
"""

import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import square  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

N, K = 6, 4
BOARD = [(x, y) for x in range(N) for y in range(N)]


def colour(p):
    return (p[0] + p[1]) % K


COUNT = Counter(colour(p) for p in BOARD)
assert [COUNT[k] for k in range(K)] == [9, 10, 9, 8]
BARS = [[(x, 1) for x in range(1, 5)], [(5, y) for y in range(2, 6)]]
for b in BARS:
    assert sorted(colour(p) for p in b) == [0, 1, 2, 3]
STRIP_A = [(x, y) for x in range(N) for y in range(4)]
STRIP_B = [(x, y) for x in range(4) for y in range(4, 6)]
CORNER = [(x, y) for x in range(4, 6) for y in range(4, 6)]
assert sorted(STRIP_A + STRIP_B + CORNER) == sorted(BOARD)
for part in (STRIP_A, STRIP_B):
    cnt = Counter(colour(p) for p in part)
    assert all(cnt[k] == len(part) // K for k in range(K))
assert Counter(colour(p) for p in CORNER) == Counter({1: 2, 0: 1, 2: 1})

S = 0.3
FILL = [tint("series1", 0.55), tint("series2", 0.55), tint("series3", 0.55), tint("series4", 0.55)]
ALT = ("Two six by six boards with the colour 0, 1, 2 or 3 written in each square, by x plus y modulo 4. Left: two "
       "bars of four squares, one in a row and one in a column; each covers the colours 0, 1, 2, 3 once. Under the "
       "board: 9, 10, 9 and 8 squares of the colours 0 to 3. Right: the board split into a four by six strip, a two "
       "by four strip and a two by two corner in the upper right; the strips hold each colour equally often, and the "
       "corner holds the colours 1 and 2 above 0 and 1.")


def board(c, hot=()):
    for p in BOARD:
        square(c, 0, 0, p, S, fill=FILL[colour(p)] if (not hot or p in hot) else "white", color="muted")
        c.label(((p[0] + 0.5) * S, (p[1] + 0.5) * S), str(colour(p)), pos="center", size="scriptsize")


@figure("d11-tile-strips", size=(FULL, 2.5), panels=2, alt=ALT)
def strips(left, right):
    board(left)
    for b in BARS:
        xs, ys = [p[0] for p in b], [p[1] for p in b]
        left.rounded_rect(min(xs) * S + 0.03, min(ys) * S + 0.03, (max(xs) + 1) * S - 0.03,
                          (max(ys) + 1) * S - 0.03, 0.06, color="ink", width=1.4)
    left.label((N * S / 2, -0.12), r"9,\ 10,\ 9,\ 8 \text{ squares of colours } 0,\ 1,\ 2,\ 3", pos="below",
               size="footnotesize")
    board(right, hot=CORNER)
    right.segment((0, 4 * S), (N * S, 4 * S), color="ink", width=1.3)
    right.segment((4 * S, 4 * S), (4 * S, N * S), color="ink", width=1.3)
    right.polygon([(0, 0), (N * S, 0), (N * S, N * S), (0, N * S)], color="ink", width=1.3)
    right.label((N * S / 2, -0.12), r"6 = 4 + 2", pos="below", size="footnotesize")
