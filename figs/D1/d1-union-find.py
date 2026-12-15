"""D1, Chapter 11, fig:union-find. A tree of the union-find forest before and after Find(5) with path compression.

Each element points to its parent, and the root 1 names the block. Left: the path 5, 4, 3, 2, 1 that Find(5) climbs
is in the accent colour. Right: after the call, 5, 4, 3 and 2 point directly to the root; the elements 6, 7 and 8 keep
their parents. The method: the program runs Find with path compression on the parent table and checks the new table
and the depths before and after.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from mhb.figlib import WIDE, figure  # noqa: E402

PARENT = {1: 1, 2: 1, 3: 2, 4: 3, 5: 4, 6: 1, 7: 3, 8: 2}


def find(par, x):
    path = [x]
    while par[path[-1]] != path[-1]:
        path.append(par[path[-1]])
    root = path[-1]
    new = dict(par)
    for y in path[:-1]:
        new[y] = root
    return path, new


def depth(par, x):
    d = 0
    while par[x] != x:
        x, d = par[x], d + 1
    return d


PATH, AFTER = find(PARENT, 5)
assert PATH == [5, 4, 3, 2, 1]
assert AFTER == {1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 3, 8: 2}
assert [depth(PARENT, x) for x in range(1, 9)] == [0, 1, 2, 3, 4, 1, 3, 2]
assert max(depth(AFTER, x) for x in AFTER) == 2

BEFORE_POS = {1: (0.6, 2.0), 2: (0.3, 1.5), 6: (1.0, 1.5), 3: (0.0, 1.0), 8: (0.6, 1.0), 4: (-0.3, 0.5),
              7: (0.3, 0.5), 5: (-0.6, 0.0)}
AFTER_POS = {1: (0.8, 2.0), 2: (-0.2, 1.3), 3: (0.3, 1.3), 4: (0.8, 1.3), 5: (1.3, 1.3), 6: (1.8, 1.3),
             8: (-0.2, 0.6), 7: (0.3, 0.6)}

ALT = ("Two rooted trees with eight numbered dots and arrows from each dot to its parent. Left: a tall tree with the "
       "root 1 at the top; a coloured chain of arrows goes from 5 up through 4, 3 and 2 to 1. Right: the same "
       "elements after the call; 2, 3, 4, 5 and 6 all point straight to 1, and 7 and 8 hang below 3 and 2.")


def draw(c, pos, par, accent):
    for x, p in par.items():
        if x == p:
            continue
        (x0, y0), (x1, y1) = pos[x], pos[p]
        dx, dy = x1 - x0, y1 - y0
        n = (dx * dx + dy * dy) ** 0.5
        s = 0.11 / n
        col = "accent" if x in accent else "ink"
        c.arrow((x0 + s * dx, y0 + s * dy), (x1 - s * dx, y1 - s * dy), color=col)
    for x, p in pos.items():
        c.point(p, str(x), pos="above" if par[x] == x else "left")


@figure("d1-union-find", size=(WIDE * 0.75, 1.7), panels=2, alt=ALT)
def union_find(a, b):
    draw(a, BEFORE_POS, PARENT, set(PATH[:-1]))
    a.caption = "before $\\mathrm{Find}(5)$"
    draw(b, AFTER_POS, AFTER, set(PATH[:-1]))
    b.caption = "after"
