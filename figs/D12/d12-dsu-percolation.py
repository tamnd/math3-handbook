"""D12, Chapter 5, fig:dsu-percolation. The clusters of open sites on a 40 by 40 grid at three densities.

The program opens the sites of the grid in one random order, from random.Random(7), and stops after the first
round(p * 1600) sites for p = 0.45, 0.59 and 0.70. It joins each open site to its open neighbours on the right and
below with union-find, as the function Clusters of examples/D12/unionfind does, and names each site by its root. The
largest cluster is dark, and the other clusters get light tints of the series colours by their root. Each cell
overlaps its right and lower neighbours by a hair, so that no seam shows between cells. The program checks the claims
of the caption: no cluster crosses from top to bottom at p = 0.45, the largest cluster crosses at p = 0.59 and at
p = 0.70, and at p = 0.70 it holds more than half of the open sites.
"""

import random

from mhb.figlib import FULL, figure, style, tint

L = 40
ORDER = list(range(L * L))
random.Random(7).shuffle(ORDER)
PS = (0.45, 0.59, 0.70)


def clusters(k):
    opened = set(ORDER[:k])
    parent = {v: v for v in opened}
    rank = dict.fromkeys(opened, 0)

    def find(x):
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    for v in opened:
        i, j = divmod(v, L)
        for w in ((v + 1) if j < L - 1 else -1, (v + L) if i < L - 1 else -1):
            if w in opened:
                a, b = find(v), find(w)
                if a != b:
                    if rank[a] < rank[b]:
                        a, b = b, a
                    parent[b] = a
                    rank[a] += rank[a] == rank[b]
    return {v: find(v) for v in opened}


STATES = []
for p in PS:
    k = round(p * L * L)
    lab = clusters(k)
    sizes = {}
    for r in lab.values():
        sizes[r] = sizes.get(r, 0) + 1
    big = max(sizes, key=sizes.get)
    rows = {v // L for v, r in lab.items() if r == big}
    STATES.append((lab, big, sizes[big] / k, 0 in rows and L - 1 in rows))
assert [s[3] for s in STATES] == [False, True, True] and STATES[2][2] > 0.5

ALT = ("Three square grids of 40 by 40 cells side by side, for p = 0.45, 0.59 and 0.70. Open cells are coloured and "
       "closed cells are white. At 0.45 the open cells form many small clusters in light colours and a dark largest "
       "cluster that does not cross the square. At 0.59 the dark cluster is thin and branched, and it reaches from "
       "the top edge to the bottom edge. At 0.70 nearly all open cells are dark.")

LIGHT = [tint(f"series{i + 1}", 0.55) for i in range(5)]


def draw(c, state, p):
    lab, big, _, _ = state
    for i in range(L):
        j = 0
        while j < L:
            v = i * L + j
            if v not in lab:
                j += 1
                continue
            r = lab[v]
            k = j
            while k + 1 < L and lab.get(i * L + k + 1) == r:
                k += 1
            fill = "ink" if r == big else LIGHT[r % 5]
            x1, y1 = k + 1 + (k + 1 < L) * 0.06, -i - 1 - (i + 1 < L) * 0.06
            c.polygon([(j, -i), (x1, -i), (x1, y1), (j, y1)], fill=fill, color=None)
            j = k + 1
    c.polygon([(0, 0), (L, 0), (L, -L), (0, -L)], color="muted", width=style.CTRL)
    c.label((L / 2, 0), f"p = {p:.2f}", pos="above", size="footnotesize")


@figure("d12-dsu-percolation", size=(FULL, 1.95), panels=3, alt=ALT)
def percolation(a, b, c):
    for canvas, state, p in zip((a, b, c), STATES, PS):
        draw(canvas, state, p)
