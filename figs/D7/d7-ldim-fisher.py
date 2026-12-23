"""D7, Chapter 8, fig:ldim-fisher. Five sets in [5] with one common element for every two, their table and the products.

The method: the sets are 1234, 15, 25, 35 and 45. The program checks all intersections and the determinant, with exact
integers.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from itertools import permutations  # noqa: E402

from ldimkit import cells, gram, numbers  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

SETS = [{1, 2, 3, 4}, {1, 5}, {2, 5}, {3, 5}, {4, 5}]
A = [[int(j in s) for j in range(1, 6)] for s in SETS]
G = gram(A)
assert all(G[i][j] == 1 for i in range(5) for j in range(5) if i != j)
assert [G[i][i] for i in range(5)] == [4, 2, 2, 2, 2]


def det(m):
    out = 0
    for s in permutations(range(len(m))):
        t = (-1) ** sum(s[i] > s[j] for j in range(len(s)) for i in range(j))
        for i, j in enumerate(s):
            t *= m[i][j]
        out += t
    return out


assert det(G) == 16
ALT = ("Three parts. Left: four points 1 to 4 in one long oval, and a point 5 above them that is joined to each of the four. "
       "Middle: a table of five rows and five columns with filled cells for the members. Right: a table of numbers with "
       "4, 2, 2, 2, 2 on the diagonal and 1 at all other places.")


@figure("d7-ldim-fisher", size=(FULL, 1.75), panels=3, aspect="equal", alt=ALT)
def fisher(a, b, c):
    at = {i: ((i - 2.5) * 1.15, 0.0) for i in range(1, 5)} | {5: (0.0, 2.3)}
    a.rounded_rect(-2.35, -0.95, 2.35, 0.42, 0.4, fill="accent!14", color="accent", width=0.9)
    for i in range(1, 5):
        a.segment(at[i], at[5], color="ink", width=0.9)
    for i, p in at.items():
        a.point(p, r=2.2, color="ink")
        a.label((p[0], p[1] - 0.5) if i < 5 else (p[0], p[1] + 0.5), str(i), pos="center", size="footnotesize")
    cells(b, A, at=(0, 5))
    for j in range(5):
        b.label((j + 0.5, 5.5), str(j + 1), pos="center", size="footnotesize", color="muted")
    numbers(c, G, at=(0, 5), mark=lambda i, j: i == j)
    b.label((2.5, -0.65), "A", pos="center", size="footnotesize")
    c.label((2.5, -0.65), r"A A^{\mathsf T}", pos="center", size="footnotesize")
