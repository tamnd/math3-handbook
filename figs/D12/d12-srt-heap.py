"""D12, Chapter 2, fig:srt-heap. A binary heap of ten keys as a tree and as an array.

The tree has the root on top, and the node of index i has the children 2i+1 and 2i+2. Below it the same keys are in
the array a_0, ..., a_9, with the index under each cell. The arrows under the array go from the cell of index 1 to its
children 3 and 4. The method: the program checks the heap property a_parent(i) >= a_i for i = 1, ..., 9, with
parent(i) = floor((i-1)/2), and that the depth of index i is floor(log2(i+1)).
"""

from mhb.figlib import FULL, figure, style, tint

KEYS = [95, 80, 90, 40, 75, 60, 85, 10, 35, 50]
N = len(KEYS)
assert all(KEYS[(i - 1) // 2] >= KEYS[i] for i in range(1, N))


def depth(i):
    return (i + 1).bit_length() - 1


assert [depth(i) for i in range(N)] == [0, 1, 1, 2, 2, 2, 2, 3, 3, 3]

ALT = ("Above, a binary tree of ten circles with the keys 95 at the root, 80 and 90 below it, then 40, 75, 60 and "
       "85, then 10, 35 and 50 at the bottom; a small index from 0 to 9 sits beside each circle. Below, a row of ten "
       "cells holds the same keys in the order 95, 80, 90, 40, 75, 60, 85, 10, 35, 50, with the indices 0 to 9 "
       "under the cells. Arrows under the row go from cell 1 to cells 3 and 4.")

W, DY, R = 6.4, 0.62, 0.2
CELL = 0.6
FILLS = {1: tint("accent", 0.5), 3: tint("accent", 0.85), 4: tint("accent", 0.85)}


def pos(i):
    d = depth(i)
    k = i - (2 ** d - 1)
    return ((k + 0.5) * W / 2 ** d, -d * DY)


@figure("d12-srt-heap", size=(FULL * 0.8, 2.6), alt=ALT)
def heap(c):
    for i in range(1, N):
        c.segment(pos((i - 1) // 2), pos(i), color="muted", width=style.CTRL)
    for i in range(N):
        x, y = pos(i)
        c.circle((x, y), R, color="ink", width=style.CTRL, fill=FILLS.get(i, "white"))
        c.label((x, y), str(KEYS[i]), pos="center", size="footnotesize")
        c.label((x, y - R), str(i), pos="below", size="scriptsize", color="muted", gap=1)
    y0 = -3 * DY - 1.25
    x0 = (W - N * CELL) / 2
    for i in range(N):
        fill = FILLS.get(i, "white")
        c.polygon([(x0 + i * CELL, y0), (x0 + (i + 1) * CELL, y0), (x0 + (i + 1) * CELL, y0 + CELL * 0.7),
                   (x0 + i * CELL, y0 + CELL * 0.7)], color="ink", width=style.CTRL, fill=fill)
        c.label((x0 + (i + 0.5) * CELL, y0 + CELL * 0.35), str(KEYS[i]), pos="center", size="footnotesize")
        c.label((x0 + (i + 0.5) * CELL, y0), str(i), pos="below", size="scriptsize", color="muted", gap=2)
    for j in (3, 4):
        p = (x0 + 1.5 * CELL, y0 - 0.36)
        q = (x0 + (j + 0.5) * CELL, y0 - 0.36)
        c.path([p, ((p[0] + q[0]) / 2, y0 - 0.36 - 0.18 * (j - 2)), q], color="accent", width=style.CTRL,
               arrow="->", smooth=True)
    c.label((x0 + N * CELL + 0.2, y0 + CELL * 0.35), r"\text{children of } i:\ 2i+1,\ 2i+2", pos="right",
            size="footnotesize")
