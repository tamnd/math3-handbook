"""D11, Chapter 12, fig:cgt-hex. Two full boards of Hex with 7 by 7 cells.

The first player owns the dark cells and wants to join the top side to the bottom side; the second player owns the
light cells and wants to join the left side to the right side. Left: a full board where the dark cells join the top
and the bottom; a chain of dark cells that does it is marked. Right: a full board where the light cells join the left
and the right; a chain is marked. The method: the program fills boards at random from fixed seeds, checks on 2000
random full boards that exactly one player joins his sides, and finds a shortest chain by breadth-first search.
"""

import math
import random
from collections import deque

from mhb.figlib import FULL, figure, tint

N = 7
NB = [(-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0)]


def chain(board, who):
    """A shortest chain of cells of who between its two sides, or None. who = 1 joins row 0 to row N - 1, who = 2
    joins column 0 to column N - 1."""
    start = [(0, j) for j in range(N)] if who == 1 else [(i, 0) for i in range(N)]
    start = [c for c in start if board[c] == who]
    prev = {c: None for c in start}
    q = deque(start)
    while q:
        c = q.popleft()
        if (c[0] if who == 1 else c[1]) == N - 1:
            path = []
            while c is not None:
                path.append(c)
                c = prev[c]
            return path
        for di, dj in NB:
            d = (c[0] + di, c[1] + dj)
            if d in board and board[d] == who and d not in prev:
                prev[d] = c
                q.append(d)
    return None


def fill(seed):
    r = random.Random(seed)
    cells = [(i, j) for i in range(N) for j in range(N)]
    r.shuffle(cells)
    return {c: 1 + k % 2 for k, c in enumerate(cells)}


for seed in range(2000):
    b = fill(seed)
    assert (chain(b, 1) is None) != (chain(b, 2) is None)

SEEDS = {}
for seed in range(100):
    b = fill(seed)
    w = 1 if chain(b, 1) else 2
    SEEDS.setdefault(w, seed)
A, B = fill(SEEDS[1]), fill(SEEDS[2])
CA, CB = chain(A, 1), chain(B, 2)
assert CA and CB and chain(A, 2) is None and chain(B, 1) is None

ALT = ("Two rhombus-shaped boards of 7 by 7 hexagons, each hexagon dark or light. Left: a chain of dark hexagons, "
       "marked with dots joined by lines, runs from the top side to the bottom side. Right: a chain of light hexagons, "
       "marked the same way, runs from the left side to the right side.")

RAD = 0.16


def centre(i, j):
    w = math.sqrt(3) * RAD
    return ((j + i / 2) * w, -i * 1.5 * RAD)


def draw(c, board, path):
    for (i, j), who in board.items():
        x, y = centre(i, j)
        pts = [(x + RAD * math.cos(math.radians(30 + 60 * k)), y + RAD * math.sin(math.radians(30 + 60 * k)))
               for k in range(6)]
        c.polygon(pts, color="muted", width=0.4, fill=tint("ink", 0.35) if who == 1 else "white")
    pts = [centre(*p) for p in path]
    c.path(pts, color="accent", width=1.4)
    for p in pts:
        c.point(p, color="accent", r=1.6)
    # the sides: thick lines along the top and bottom rows, dashed along the left and right columns
    top = [centre(0, j) for j in range(N)]
    bot = [centre(N - 1, j) for j in range(N)]
    c.segment((top[0][0] - 0.1, top[0][1] + 0.22), (top[-1][0] + 0.1, top[-1][1] + 0.22), color="ink", width=1.2)
    c.segment((bot[0][0] - 0.1, bot[0][1] - 0.22), (bot[-1][0] + 0.1, bot[-1][1] - 0.22), color="ink", width=1.2)
    lf = [centre(i, 0) for i in range(N)]
    rt = [centre(i, N - 1) for i in range(N)]
    c.segment((lf[0][0] - 0.24, lf[0][1] + 0.05), (lf[-1][0] - 0.24, lf[-1][1] - 0.05), color="ink", width=0.8,
              dash="dashed")
    c.segment((rt[0][0] + 0.24, rt[0][1] + 0.05), (rt[-1][0] + 0.24, rt[-1][1] - 0.05), color="ink", width=0.8,
              dash="dashed")


@figure("d11-cgt-hex", size=(FULL, 2.2), panels=2, alt=ALT)
def hexes(left, right):
    draw(left, A, CA)
    draw(right, B, CB)
