"""S7, Chapter 10, fig:cubv-same-cubes. The same 6 cubes make three different solids: (a) a row of 6, (b) a block
3 long and 2 high, (c) a staircase of columns 3, 2 and 1 high. Each solid has a volume of 6 cubes.

Method: three lists of unit cubes; the asserts check that each has 6 different cubes and that each solid is joined
(every cube touches another cube face to face).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import block, cubes, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

ROW = block(6, 1, 1)
WALL = block(3, 1, 2)
STAIR = [(i, 0, k) for i in range(3) for k in range(3 - i)]


def joined(cells):
    s = set(cells)
    seen, todo = {cells[0]}, [cells[0]]
    while todo:
        x, y, z = todo.pop()
        for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            q = (x + d[0], y + d[1], z + d[2])
            if q in s and q not in seen:
                seen.add(q)
                todo.append(q)
    return len(seen) == len(s)


for s in (ROW, WALL, STAIR):
    assert len(s) == len(set(s)) == 6 and joined(s)


@figure("s7-cubv-same-cubes", size=(FULL, 1.25), panels=3, ratios=(7, 4, 4), share=True, alt="Three solids, each made of the same 6 cubes: a row of 6 cubes, a block 3 cubes long and 2 high, and a staircase with columns of 3, 2 and 1 cubes.")
def cubv_same_cubes(a, b, c):
    for p, s, cap in ((a, ROW, "a row"), (b, WALL, "a wall"), (c, STAIR, "a staircase")):
        kid(p)
        cubes(p, s)
        p.caption = cap
