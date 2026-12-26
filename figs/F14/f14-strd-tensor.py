"""F14, Chapter 3, fig:strd-tensor. The exchange lemma as a grid of interchange moves.

The program goes from the upper route to the lower route by passing one square at a time, and counts the squares.
"""

from mhb.figlib import FULL, figure

from _f14 import Diagram

M, N = 3, 2                                            # the numbers of layers of d and of e
route, last = "d" * M + "e" * N, "e" * N + "d" * M
moves = 0
while route != last:
    i = route.index("de")                              # a layer of d just before a layer of e
    route = route[:i] + "ed" + route[i + 2:]
    moves += 1
assert moves == M * N == 6

ALT = ("A grid with four columns and three rows of points. The point in the column i and the row j is the word p_i q_j. "
       "Arrows to the right are layers of d, and arrows down are layers of e. The upper route goes right along the top "
       "row and then down the last column. The lower route, dashed, goes down the first column and then right along the "
       "last row. Between them there are six squares.")


@figure("f14-strd-tensor", size=(FULL, 2.5), alt=ALT)
def tensor(a):
    d = Diagram(a, size="small", label_size="footnotesize")
    for i in range(M + 1):
        for j in range(N + 1):
            d.obj(f"{i}{j}", (2.5 * i, -1.45 * j), rf"p_{i} \, q_{j}")
    for j in range(N + 1):
        for i in range(1, M + 1):
            upper, lower = j == 0, j == N
            d.arr(f"{i - 1}{j}", f"{i}{j}", rf"l_{i} \cdot q_{j}" if upper or lower else "",
                  side="left" if upper else "right", color="accent" if upper else "ink" if lower else "muted",
                  width=1.2 if upper or lower else 0.6, dash="dashed" if lower else "solid")
    for i in range(M + 1):
        for j in range(1, N + 1):
            upper, lower = i == M, i == 0
            d.arr(f"{i}{j - 1}", f"{i}{j}", rf"p_{i} \cdot k_{j}" if upper or lower else "",
                  side="left" if upper else "right", color="accent" if upper else "ink" if lower else "muted",
                  width=1.2 if upper or lower else 0.6, dash="dashed" if lower else "solid")
    for i in range(M):
        for j in range(N):
            a.label((2.5 * i + 1.25, -1.45 * j - 0.725), r"\sim", pos="center", size="small", color="muted")
    a.text((3.75, 0.85), "first the layers of d, then those of e", size="footnotesize", color="accent")
    a.text((3.75, -3.75), "first the layers of e, then those of d", size="footnotesize")
