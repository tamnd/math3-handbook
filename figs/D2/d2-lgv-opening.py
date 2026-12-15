"""D2, Chapter 2, fig:lgv-opening. Three lattice paths that do not meet, from three sources to three sinks.

The paths encode the rows of the plane partition ((3, 2, 2, 0), (2, 2, 1, 0), (1, 1, 0, 0)) in the 3 by 4 by 3 box, as
in Section 2.4: row r gives the path from A_r = (r, -r) to B_r = (r + 4, 3 - r) whose E steps lie at the heights
pi_{r,4} - r, ..., pi_{r,1} - r. The method: the program builds the three paths, checks that their steps are E and N,
that they end at the sinks and that no two of them share a point. It also counts all families of three paths from the
A's to the B's that share no point, by brute force, and checks that the count is det(C(7, 4 - i + j)) = 4116, the
number of plane partitions in the box.
"""

from itertools import product
from math import comb

from mhb.figlib import FULL, figure, style

A, B, C = 3, 4, 3
PI = [[3, 2, 2, 0], [2, 2, 1, 0], [1, 1, 0, 0]]


def row_path(r, row):
    """The path of row r (1-based): from (r, -r), E steps at the heights row[j] - r read from the last entry."""
    x, y = r, -r
    pts = [(x, y)]
    for h in reversed(row):
        while y < h - r:
            y += 1
            pts.append((x, y))
        x += 1
        pts.append((x, y))
    while y < C - r:
        y += 1
        pts.append((x, y))
    return pts


PATHS = [row_path(r + 1, PI[r]) for r in range(A)]
for r, p in enumerate(PATHS, start=1):
    assert p[-1] == (r + B, C - r)
    assert all((q[0] - s[0], q[1] - s[1]) in ((1, 0), (0, 1)) for s, q in zip(p, p[1:]))
assert all(not set(PATHS[i]) & set(PATHS[j]) for i in range(A) for j in range(i + 1, A))


def paths(s, t):
    if s == t:
        return [[s]]
    out = []
    for d in ((1, 0), (0, 1)):
        q = (s[0] + d[0], s[1] + d[1])
        if q[0] <= t[0] and q[1] <= t[1]:
            out += [[s] + p for p in paths(q, t)]
    return out


ALL = [paths((r, -r), (r + B, C - r)) for r in range(1, A + 1)]
COUNT = 0
for fam in product(*ALL):
    sets = [set(p) for p in fam]
    COUNT += all(not sets[i] & sets[j] for i in range(A) for j in range(i + 1, A))


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


assert COUNT == det3([[comb(B + C, B - i + j) for j in range(A)] for i in range(A)]) == 4116

ALT = ("A square grid with three staircase paths of unit steps to the right and up, in three colours. They start at "
       "three points A1, A2, A3 on a line going down to the right, end at three points B1, B2, B3 on a parallel line, "
       "and no two of them touch.")


@figure("d2-lgv-opening", size=(FULL, 1.95), alt=ALT)
def opening(c):
    c.grid(0.5, 7.5, -3.5, 2.5, step=1.0, color="light")
    for r, p in enumerate(PATHS, start=1):
        col = f"series{r}"
        c.polyline(p, color=col, width=style.CURVE)
        c.point(p[0], rf"A_{r}", pos="below left", color=col, r=2.2)
        c.point(p[-1], rf"B_{r}", pos="above right", color=col, r=2.2)
