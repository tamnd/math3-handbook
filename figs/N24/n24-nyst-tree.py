"""N24, Chapter 12, fig:nyst-tree. The near squares and the far list of one square on the level 4 of the tree.

The level 4 has 16 times 16 squares. The far list has the squares that are not near the chosen square, but whose parents are
near its parent. The program finds both lists from this definition and checks their numbers, 9 and 27.
"""

from mhb.figlib import FULL, figure, tint

M = 16
T = (6, 6)


def near(s, t):
    return max(abs(s[0] - t[0]), abs(s[1] - t[1])) <= 1


ALL = [(i, j) for i in range(M) for j in range(M)]
NEAR = [s for s in ALL if near(s, T)]
FAR = [s for s in ALL if not near(s, T) and near((s[0] // 2, s[1] // 2), (T[0] // 2, T[1] // 2))]
assert len(NEAR) == 9 and len(FAR) == 27
_box = {i for i, _ in NEAR + FAR}
assert _box == set(range(4, 10)) and len(NEAR + FAR) == 36
assert min(max(abs(s[0] - T[0]), abs(s[1] - T[1])) for s in FAR) == 2

ALT = ("A square grid of 16 by 16 cells with thicker lines around each block of 2 by 2 cells. One cell is black. The eight "
       "cells around it are dark. Twenty-seven light cells fill the rest of a block of 6 by 6 cells, one cell further on the "
       "upper and the right side than on the lower and the left side. All other cells are white.")


@figure("n24-nyst-tree", size=(FULL * 0.62, 3.1), alt=ALT)
def tree(c):
    def cell(s, fill):
        i, j = s
        c.polygon([(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)], fill=fill, color=None)

    for s in FAR:
        cell(s, tint("accent", 0.75))
    for s in NEAR:
        cell(s, "ink" if s == T else tint("accent", 0.3))
    for k in range(M + 1):
        w, col = (1.0, "ink") if k % 2 == 0 else (0.4, "muted")
        c.segment((k, 0), (k, M), color=col, width=w)
        c.segment((0, k), (M, k), color=col, width=w)
