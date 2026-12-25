"""N3, Chapter 1, fig:ms-taxicab-paths.

Shortest paths on a grid of streets from p = (0, 0) to q = (4, 3). Each path that goes only right and up has the
taxicab length 4 + 3 = 7; four of the 35 such paths are drawn. The straight segment, of length 5, is not a path along
the streets.

The method: each path is a list of grid points; the program checks that each step has length 1 and goes right or
up, that each path has length 7 = d_1(p, q), that the paths differ, and that there are C(7, 3) = 35 such paths.
"""

import math

from mhb.figlib import FULL, figure

P, Q = (0, 0), (4, 3)
MOVES = ["RRRRUUU", "UUURRRR", "RURURUR", "URRRUUR"]


def walk(moves):
    pts, (x, y) = [P], P
    for m in moves:
        x, y = (x + 1, y) if m == "R" else (x, y + 1)
        pts.append((x, y))
    return pts


PATHS = [walk(m) for m in MOVES]
assert all(p[-1] == Q and len(p) - 1 == abs(Q[0] - P[0]) + abs(Q[1] - P[1]) == 7 for p in PATHS)
assert len(set(MOVES)) == len(MOVES) and math.comb(7, 3) == 35
assert math.hypot(*Q) == 5
ALT = ("A grid of streets four blocks wide and three blocks high. The points p at (0, 0) and q at (4, 3) are marked. "
       "Four staircase paths from p to q are drawn in four colours, each going only right and up along the streets, "
       "each of length 7. A dashed straight segment from p to q, of length 5, crosses the blocks.")
COLORS = ["series1", "series2", "series3", "series4"]
DASH = ["solid", "dashed", "dotted", "dash dot"]


@figure("n3-ms-taxicab-paths", size=(FULL, 2.0), alt=ALT)
def taxicab(c):
    c.view(-0.4, 4.4, -0.4, 3.4)
    c.grid(0, 4, 0, 3, step=1)
    off = [(0.0, 0.0), (0.0, 0.0), (-0.05, 0.05), (0.05, -0.05)]
    for pts, col, ds, (dx, dy) in zip(PATHS, COLORS, DASH, off):
        c.path([(x + dx, y + dy) for x, y in pts], color=col, width=1.0, dash=ds)
    c.segment(P, Q, color="muted", dash="dashed", width=0.6)
    c.point(P, "p", pos="below left")
    c.point(Q, "q", pos="above right")
