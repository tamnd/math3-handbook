"""C7, Chapter 7, fig:tuni-minors. Four square parts of one matrix, with the determinants 1, 0, -1 and -2.

The program computes the four determinants, and checks that every part with one or two rows is allowed."""

from itertools import combinations

from mhb.figlib import FULL, figure, tint

M = [[1, 1, 0, 0], [1, 0, 1, 1], [0, 1, 1, 1], [0, 0, 1, 0]]


def det(m):
    return m[0][0] if len(m) == 1 else sum((-1) ** j * m[0][j] * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))


def part(rows, cols):
    return [[M[i][j] for j in cols] for i in rows]


PARTS = [((0, 1), (1, 2), 1), ((1, 2), (2, 3), 0), ((0, 1), (0, 1), -1), ((0, 1, 2), (0, 1, 2), -2)]
assert all(det(part(r, c)) == d for r, c, d in PARTS)
assert all(abs(det(part(r, c))) <= 1 for k in (1, 2) for r in combinations(range(4), k) for c in combinations(range(4), k))

ALT = ("The matrix with the rows 1 1 0 0, 1 0 1 1, 0 1 1 1 and 0 0 1 0, four times. Shaded squares mark a part of it. The rows 1, 2 and the "
       "columns 2, 3 have the determinant 1. The rows 2, 3 and the columns 3, 4 have the determinant 0. The rows 1, 2 and the columns 1, 2 "
       "have the determinant -1. The rows 1, 2, 3 and the columns 1, 2, 3 have the determinant -2, and a dashed box surrounds this number.")


@figure("c7-tuni-minors", size=(FULL, 1.6), panels=4, alt=ALT)
def minors(*panels):
    for c, (rows, cols, d) in zip(panels, PARTS):
        c.view(-0.5, 4.5, -1.3, 4.3)
        for i in range(4):
            for j in range(4):
                inside = i in rows and j in cols
                if inside:
                    c.polygon([(j, 3 - i), (j + 1, 3 - i), (j + 1, 4 - i), (j, 4 - i)], fill=tint("accent", 0.65), color="white", width=0.6)
                c.label((j + 0.5, 3.5 - i), str(M[i][j]), pos="center", color="ink" if inside else "muted")
        for x, s in ((-0.1, 1), (4.1, -1)):
            c.polyline([(x + 0.2 * s, 4.1), (x, 4.1), (x, -0.1), (x + 0.2 * s, -0.1)], color="ink", width=0.7)
        c.label((2, -0.8), rf"\det = {d}", pos="center", color="accent" if abs(d) > 1 else "ink")
        if abs(d) > 1:
            c.polygon([(0.5, -1.25), (3.5, -1.25), (3.5, -0.35), (0.5, -0.35)], color="accent", width=0.9, dash="dashed")
