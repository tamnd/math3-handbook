"""C21, Chapter 3, fig:nfix-hex. A full Hex board with m = 7 and a winning chain of black cells.

The cells are (a, b) with 1 <= a, b <= 7, and (a, b), (a', b') are neighbors when (a' - a, b' - b) is one of
(+-1, 0), (0, +-1), (1, 1), (-1, -1). The cell (a, b) is drawn as a hexagon with the center (a - b/2, b sqrt(3)/2);
the program checks that two cells are neighbors exactly when their centers are at distance 1, so that neighbors
share a side of their hexagons. The colors come from a fixed pattern. The program checks that Black has a chain
from the column a = 1 to the column a = 7, that White has no chain from the row b = 1 to the row b = 7 (as the Hex
theorem says, since the board is full), and it draws a shortest black chain, found by breadth first search.
"""

import math
from collections import deque

from mhb.figlib import figure

M = 7
S3 = math.sqrt(3) / 2
STEPS = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)]
CELLS = [(a, b) for a in range(1, M + 1) for b in range(1, M + 1)]
# the rows b = 7 (top) down to b = 1 (bottom); B is black and W is white, the entry a = 1 first
ROWS = ["WBWWBWB",
        "BBWBBWW",
        "WBBWBBW",
        "BWBWWBB",
        "WWBBWBW",
        "BWWBBWB",
        "WBWWBWW"]
COLOR = {(a, b): ROWS[M - b][a - 1] for a, b in CELLS}


def centre(c):
    a, b = c
    return (a - b / 2, b * S3)


def neighbors(c):
    return [(c[0] + da, c[1] + db) for da, db in STEPS if (c[0] + da, c[1] + db) in COLOR]


for c in CELLS:
    for d in CELLS:
        assert (d in neighbors(c)) == (abs(math.dist(centre(c), centre(d)) - 1) < 1e-9)


def chain(colour, start, goal):
    """A shortest chain of cells of the colour from a cell with start(c) to a cell with goal(c), or None."""
    prev = {c: None for c in CELLS if COLOR[c] == colour and start(c)}
    todo = deque(prev)
    while todo:
        c = todo.popleft()
        if goal(c):
            out = []
            while c is not None:
                out.append(c)
                c = prev[c]
            return out[::-1]
        for d in neighbors(c):
            if COLOR[d] == colour and d not in prev:
                prev[d] = c
                todo.append(d)
    return None


BLACK = chain("B", lambda c: c[0] == 1, lambda c: c[0] == M)
assert BLACK is not None and all(COLOR[c] == "B" for c in BLACK)
assert all(d in neighbors(c) for c, d in zip(BLACK, BLACK[1:]))
assert chain("W", lambda c: c[1] == 1, lambda c: c[1] == M) is None


def hexagon(c, r=1 / math.sqrt(3)):
    """The hexagon of the cell c: corners at the distance r from the center, with two sides vertical."""
    x, y = centre(c)
    return [(x + r * math.cos(math.radians(30 + 60 * i)), y + r * math.sin(math.radians(30 + 60 * i)))
            for i in range(6)]


ALT = ("A board of 49 hexagons in the shape of a rhombus, 7 by 7, each hexagon black or white. An accent line runs "
       "through the centers of a chain of neighboring black hexagons from the left side of the board to the right "
       "side.")


@figure("c21-nfix-hex", size=(3.6, 2.3), alt=ALT)
def hex_board(p):
    p.view(-3.3, M + 0.2, 0.2, M * S3 + 0.7)
    for c in CELLS:
        p.polygon(hexagon(c), fill="black" if COLOR[c] == "B" else "white", color="ink", width=0.5)
    p.path([centre(c) for c in BLACK], color="white", width=4.0)
    p.path([centre(c) for c in BLACK], color="accent", width=2.0)
    for c in (BLACK[0], BLACK[-1]):
        p.point(centre(c), color="white", r=3.4)
        p.point(centre(c), color="accent", r=2.4)
