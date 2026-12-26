"""N20, Chapter 7, fig:isop-knothe. The Knothe map T(x, y) = (x^2, y / x) from the triangle 0 < y < x < 1 to the unit square.

The curves in the triangle are x = sqrt(i / 5) and y = j x / 5. The program checks with polygons that all 25 cells have the area 1/50,
that T maps the corners of the cells to the grid, and that det DT = 2.
"""

import math

from mhb.figlib import FULL, figure, tint

N = 5


def back(p, q):
    return math.sqrt(p), q * math.sqrt(p)


def area(p):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2


CELLS = {(i, j): [back(p / N, q / N) for p, q in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))] for i in range(N) for j in range(N)}
for c in CELLS.values():
    assert abs(area(c) - 1 / (2 * N * N)) < 1e-12
for i in range(1, N + 1):
    for j in range(N + 1):
        x, y = back(i / N, j / N)
        assert abs(x * x - i / N) < 1e-12 and abs(y / x - j / N) < 1e-12
e = 1e-5
for x, y in ((0.3, 0.1), (0.8, 0.7)):
    d = [((x + e) ** 2 - (x - e) ** 2) / 2 / e, 0, (y / (x + e) - y / (x - e)) / 2 / e, 1 / x]
    assert abs(d[0] * d[3] - d[1] * d[2] - 2) < 1e-6
ALT = ("In (a) a triangle with the corners (0, 0), (1, 0) and (1, 1). Vertical segments and rays from the corner at 0 divide it into "
       "25 cells of equal area. In (b) the unit square with a grid of 25 equal squares. Two cells of (a), one at the corner 0, and "
       "their images in (b) are colored.")


@figure("n20-isop-knothe", size=(FULL * 0.95, 2.5), panels=2, share=True, alt=ALT)
def draw(a, b):
    for i, j in ((0, 3), (3, 1)):
        a.region(CELLS[i, j], color="accent", k=0.6)
        b.region([((i + u) / N, (j + v) / N) for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))], color="accent", k=0.6)
    for i in range(1, N):
        x = math.sqrt(i / N)
        a.segment((x, 0), (x, x), color="accent", width=0.8)
        a.segment((0, 0), (1, i / N), color="ink", width=0.6)
        b.segment((i / N, 0), (i / N, 1), color="accent", width=0.8)
        b.segment((0, i / N), (1, i / N), color="ink", width=0.6)
    a.path([(0, 0), (1, 0), (1, 1)], closed=True, color="ink", width=1.0)
    b.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="ink", width=1.0)
    a.label((0, 0), "0", pos="left", gap=3)
    a.label((1, 0), "1", pos="right", gap=3)
    a.label((1, 1), "(1, 1)", pos="left", gap=5)
    b.label((0, 0), "0", pos="left", gap=3)
    b.label((1, 0), "1", pos="right", gap=3)
    b.label((0, 1), "1", pos="left", gap=3)
