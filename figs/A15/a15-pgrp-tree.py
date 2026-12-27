"""A15, Chapter 2, fig:pgrp-tree. The binary tree whose symmetries are the Sylow 2-subgroup of S_8.

The program checks that the three exchanges generate a group of order 128, the power of 2 in 8!."""

import math

from mhb.figlib import FULL, figure, tint


def swap(*pairs):
    p = list(range(8))
    for a, b in pairs:
        p[a], p[b] = b, a
    return tuple(p)


GENS = [swap((0, 1)), swap((0, 2), (1, 3)), swap((0, 4), (1, 5), (2, 6), (3, 7))]
seen, todo = {tuple(range(8))}, [tuple(range(8))]
while todo:
    g = todo.pop()
    for h in GENS:
        x = tuple(h[i] for i in g)
        if x not in seen:
            seen.add(x)
            todo.append(x)
assert len(seen) == 128 == math.factorial(8) & -math.factorial(8)

NODES = {(k, j): (j * 2**k + (2**k - 1) / 2, 0.85 * k) for k in range(4) for j in range(2 ** (3 - k))}
FILLED = [(1, 0), (2, 0), (3, 0)]     # the nodes of (0 1), of (0 2)(1 3) and of the third generator
ALT = ("A binary tree. The root has two branches, and each node below it has two branches again, down to the eight leaves 0 to 7. The root, its "
       "left child and the left child of that node are filled. Two frames are around the subtree with the leaves 0 to 3 and the "
       "subtree with the leaves 4 to 7, and a double arrow goes between the frames.")


@figure("a15-pgrp-tree", size=(FULL, 2.5), alt=ALT)
def tree(c):
    for x0, x1 in ((-0.4, 3.4), (3.6, 7.4)):
        c.rounded_rect(x0, -0.5, x1, 2.0, 0.2, color="muted", width=0.6, fill=tint("accent", 0.9))
    for (k, j), p in NODES.items():
        if k:
            for i in (2 * j, 2 * j + 1):
                c.segment(p, NODES[k - 1, i], width=0.9)
    for (k, j), p in NODES.items():
        if k:
            c.circle(p, 0.13, color="ink", width=0.9, fill="accent" if (k, j) in FILLED else "white")
        else:
            c.point(p, str(j), pos="below", r=2, size="footnotesize")
    c.arrow((2.75, 1.45), (4.25, 1.45), both=True, color="accent", width=1.4)
