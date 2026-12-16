"""D2, Chapter 6, fig:tfm-domino-states. The reachable cut states of a 3 by n strip and the transfer graph.

The method: the program builds the transfer matrix of a column of height 3 as in alg:tfm-domino, finds the states
reachable from 0, checks that they are 0, 1, 3, 4, 6 and 7 with ten edges, and checks that the closed walks at 0 of
lengths 0 to 8 number 1, 0, 3, 0, 11, 0, 41, 0, 153.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import WIDE, figure, style, tint  # noqa: E402
from tfmkit import edge  # noqa: E402

M = 3


def row(s):
    out = []

    def fill(r, nxt):
        if r == M:
            out.append(nxt)
        elif s >> r & 1:
            fill(r + 1, nxt)
        else:
            fill(r + 1, nxt | 1 << r)
            if r + 1 < M and not s >> (r + 1) & 1:
                fill(r + 2, nxt)

    fill(0, 0)
    return out


T = {s: row(s) for s in range(1 << M)}
seen, todo = {0}, [0]
while todo:
    for t in T[todo.pop()]:
        if t not in seen:
            seen.add(t)
            todo.append(t)
assert sorted(seen) == [0, 1, 3, 4, 6, 7]
EDGES = [(s, t) for s in sorted(seen) for t in T[s]]
assert len(EDGES) == 10
v = {s: int(s == 0) for s in seen}
counts = []
for _ in range(9):
    counts.append(v[0])
    w = {s: 0 for s in seen}
    for s, t in EDGES:
        w[t] += v[s]
    v = w
assert counts == [1, 0, 3, 0, 11, 0, 41, 0, 153]

ALT = ("Six states, each drawn as a column of three cells with the cells covered from the left coloured: the empty "
       "column 0 in the middle, the full column 7 to its left, and the states 1 and 6 above and 4 and 3 below to "
       "the right. Arrows join 0 and 7 both ways, 0 and 1 both ways, 1 and 6 both ways, 0 and 4 both ways, and 4 "
       "and 3 both ways.")

POS = {0: (0.0, 0.0), 7: (-2.6, 0.0), 1: (2.2, 1.0), 6: (4.6, 1.0), 4: (2.2, -1.0), 3: (4.6, -1.0)}
R = 0.55


def state(c, s, p):
    x, y = p
    h = 0.3
    for r in range(M):
        ya = y + 1.5 * h - r * h
        fill = tint("accent", 0.45) if s >> r & 1 else "white"
        c.polygon([(x - h / 2, ya), (x + h / 2, ya), (x + h / 2, ya - h), (x - h / 2, ya - h)], fill=fill,
                  color="ink", width=style.CTRL)
    c.label((x + h / 2, y + 1.5 * h), str(s), pos="above right", size="footnotesize")


@figure("d2-tfm-domino-states", size=(5.0, 2.2), alt=ALT)
def states(c):
    for s, p in POS.items():
        state(c, s, p)
    for s, t in EDGES:
        edge(c, POS[s], POS[t], R, k=0.12)
