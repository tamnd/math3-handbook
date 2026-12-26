"""D2, Chapter 4, fig:qan-box-paths. Words, lattice paths and partitions in a box.

Left: the word u = 010011010 of four ones and five zeros as a path in the 4 x 5 box, a one a step E and a zero a step
N. The cells above the path form the partition (4, 3, 1, 1) in English position, and their number 9 is inv(u).
Right: the paths to (k, n - k) split by their last step, which gives the first q-Pascal rule. The method: the program
computes the cells above the path, checks their number against inv(u), and reads off the row lengths.
"""

from mhb.figlib import FULL, figure, style, tint

U = [0, 1, 0, 0, 1, 1, 0, 1, 0]
K, M = sum(U), len(U) - sum(U)


def inv(u):
    return sum(u[i] > u[j] for i in range(len(u)) for j in range(i + 1, len(u)))


def path(u):
    pts = [(0, 0)]
    for a in u:
        x, y = pts[-1]
        pts.append((x + 1, y) if a else (x, y + 1))
    return pts


def above(u, top):
    cells, x, h = [], 0, 0
    for a in u:
        if a:
            cells += [(x, y) for y in range(h, top)]
            x += 1
        else:
            h += 1
    return cells


CELLS = above(U, M)
assert len(CELLS) == inv(U) == 9
ROWS = sorted((sum(1 for (x, y) in CELLS if y == r) for r in range(M)), reverse=True)
assert [r for r in ROWS if r] == [4, 3, 1, 1]

ALT = ("Two panels. Left: a grid 4 cells wide and 5 high with a staircase path from the bottom left to the top right "
       "corner, labelled by the word 010011010. The 9 cells above the path are shaded; their rows have 4, 3, 1 and 1 "
       "cells. Right: two 3 by 3 grids with the top right corner marked; in the first the path arrives by a last "
       "step E from the left, in the second by a last step N from below, where the whole top row lies above the path.")


def grid(c, ox, w, h):
    for t in range(w + 1):
        c.segment((ox + t, 0), (ox + t, h), color="light", width=style.CTRL)
    for t in range(h + 1):
        c.segment((ox, t), (ox + w, t), color="light", width=style.CTRL)


def cell(c, x, y, k):
    c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], fill=tint("accent", k), color="light",
              width=style.CTRL)


@figure("d2-qan-box-paths", size=(FULL, 2.2), panels=2, alt=ALT)
def box(a, b):
    for (x, y) in CELLS:
        cell(a, x, y, 0.45)
    grid(a, 0, K, M)
    a.polyline(path(U), color="ink", width=style.VECTOR)
    a.label((K / 2, -0.8), r"u = 010011010,\ \operatorname{inv}(u) = 9", pos="center", size="footnotesize")
    # right panel: a path ending in E and a path ending in N
    w, h = 3, 3
    for ox, u, lab in ((0, [0, 1, 0, 0, 1, 1], r"\binom{n - 1}{k - 1}_q"), (4.5, [1, 0, 1, 1, 0, 0], r"q^{k} \binom{n - 1}{k}_q")):
        for (x, y) in above(u, h):
            cell(b, ox + x, y, 0.4 if (u[-1] == 0 and y == h - 1) else 0.75)
        grid(b, ox, w, h)
        pts = [(ox + x, y) for (x, y) in path(u)]
        b.polyline(pts[:-1], color="ink", width=style.VECTOR)
        b.polyline(pts[-2:], color="accent", width=2 * style.VECTOR)
        b.label((ox + 1.5, -0.9), lab, pos="center", size="footnotesize")
        b.point((ox + w, h), color="ink")
