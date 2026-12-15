"""D11, Chapter 9, fig:ogr-model. The four knights on a board of three by three cells, turned into a graph.

Left: the board with two white knights (hollow) in the top corners and two black knights (filled) in the bottom
corners. Each knight move between two of the eight outer cells is drawn as an edge; the centre cell has no move.
Right: the same graph drawn as a cycle of eight cells. The knights sit in the order black, black, white, white
around it, and they cannot pass each other. The method: the program checks that the knight moves on the outer cells
form one cycle of length 8. A breadth-first search finds that 280 of the 420 positions can be reached, and that 16
moves are needed and enough to swap the white and the black knights.
"""

import math
from collections import deque

from mhb.figlib import FULL, figure

CELLS = [(x, y) for x in range(3) for y in range(3) if (x, y) != (1, 1)]
MOVES = {(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)}
NB = {c: [d for d in CELLS if (d[0] - c[0], d[1] - c[1]) in MOVES] for c in CELLS}
assert all(len(v) == 2 for v in NB.values())
CYCLE = [(0, 0)]
while len(CYCLE) < 8:
    CYCLE.append(next(d for d in NB[CYCLE[-1]] if d not in CYCLE))
assert CYCLE[0] in NB[CYCLE[-1]]
WHITE, BLACK = {(0, 2), (2, 2)}, {(0, 0), (2, 0)}


def swap_distance():
    start, goal = (frozenset(WHITE), frozenset(BLACK)), (frozenset(BLACK), frozenset(WHITE))
    dist, todo = {start: 0}, deque([start])
    while todo:
        w, b = todo.popleft()
        for side in (0, 1):
            mine = (w, b)[side]
            for c in mine:
                for d in NB[c]:
                    if d not in w and d not in b:
                        new = (mine - {c}) | {d}
                        s = (new, b) if side == 0 else (w, new)
                        if s not in dist:
                            dist[s] = dist[(w, b)] + 1
                            todo.append(s)
    return dist[goal], len(dist)


assert swap_distance() == (16, 280)

S = 0.62
ALT = ("Left: a three by three board. Hollow circles in the two top corners are the white knights, and filled "
       "circles in the two bottom corners are the black knights. Lines join the centres of the eight outer cells "
       "that are a knight move apart; they form a star-like closed path. Right: the same eight cells as the corners "
       "of an octagon, each joined to its two neighbours. Going round, the knights sit black, empty, black, empty, "
       "white, empty, white, empty.")


def knight(c, p, cell):
    if cell in WHITE:
        c.circle(p, 0.1, color="ink", width=1.0, fill="white")
    elif cell in BLACK:
        c.circle(p, 0.1, color="ink", width=1.0, fill="ink")
    else:
        c.point(p, r=1.8, color="muted")


@figure("d11-ogr-model", size=(FULL, 2.2), panels=2, alt=ALT)
def model(left, right):
    for x in range(3):
        for y in range(3):
            left.polygon([(x * S, y * S), ((x + 1) * S, y * S), ((x + 1) * S, (y + 1) * S), (x * S, (y + 1) * S)],
                         color="muted", width=0.5, fill="light" if (x, y) == (1, 1) else "white")
    centre = {c: ((c[0] + 0.5) * S, (c[1] + 0.5) * S) for c in CELLS}
    for i in range(8):
        a, b = CYCLE[i], CYCLE[(i + 1) % 8]
        left.segment(centre[a], centre[b], color="accent", width=0.9)
    for c in CELLS:
        knight(left, centre[c], c)

    oct_ = {c: (0.9 * math.cos(math.radians(90 - 45 * i)), 0.9 * math.sin(math.radians(90 - 45 * i)))
            for i, c in enumerate(CYCLE)}
    for i in range(8):
        right.segment(oct_[CYCLE[i]], oct_[CYCLE[(i + 1) % 8]], color="accent", width=1.2)
    for c in CELLS:
        knight(right, oct_[c], c)
        x, y = oct_[c]
        right.label((1.3 * x, 1.3 * y), f"({c[0]}, {c[1]})", pos="center", size="scriptsize")
