"""D1, Chapter 2, fig:lattice-paths. Lattice paths from (0, 0) to (4, 2) as words and as sums.

(a) The path EENENE on the grid, each step marked with its letter, and its word with the places of the letters E. (b)
The number of paths from (0, 0) to each grid point, written at the point. The method: the program counts the paths
to each point by the sum rule, from the left and from below, and checks each number against binom(i + j, i) and
against a brute-force count over all words in E and N; it checks that the word of (a) has E at places 1, 2, 4, 6.
"""

from itertools import product
from math import comb

from mhb.figlib import FULL, figure, tint

M, N = 4, 2
WORD = "EENENE"
assert WORD.count("E") == M and WORD.count("N") == N
assert [i + 1 for i, s in enumerate(WORD) if s == "E"] == [1, 2, 4, 6]

COUNT = {}
for i in range(M + 1):
    for j in range(N + 1):
        COUNT[i, j] = 1 if i == 0 or j == 0 else COUNT[i - 1, j] + COUNT[i, j - 1]
        assert COUNT[i, j] == comb(i + j, i)
        brute = sum(1 for w in product("EN", repeat=i + j) if w.count("E") == i)
        assert COUNT[i, j] == brute
assert COUNT[M, N] == 15

ALT = ("Two panels with a grid of 5 by 3 points. (a) A thick path from the lower left corner (0, 0) to the upper "
       "right corner (4, 2), with steps E, E, N, E, N, E written along it, and under the grid the word EENENE with "
       "the places 1, 2, 4, 6 of the letters E marked. (b) The same grid with a number at each point: the bottom "
       "row and left column hold 1; the middle row reads 1, 2, 3, 4, 5; the top row reads 1, 3, 6, 10, 15.")

U = 0.5             # the side of a grid square


def grid(c):
    for i in range(M + 1):
        c.segment((i * U, 0), (i * U, N * U), color="muted", width=0.5)
    for j in range(N + 1):
        c.segment((0, j * U), (M * U, j * U), color="muted", width=0.5)


@figure("d1-lattice-paths", size=(FULL, 2.0), panels=2, alt=ALT)
def paths(a, b):
    grid(a)
    p = (0, 0)
    for s in WORD:
        q = (p[0] + 1, p[1]) if s == "E" else (p[0], p[1] + 1)
        a.segment((p[0] * U, p[1] * U), (q[0] * U, q[1] * U), color="accent", width=2.0)
        mid = ((p[0] + q[0]) * U / 2, (p[1] + q[1]) * U / 2)
        a.label(mid, r"\mathrm{" + s + "}", pos="below" if s == "E" else "left", color="accent", size="footnotesize")
        p = q
    a.point((0, 0), r=2.0)
    a.point((M * U, N * U), r=2.0)
    a.label((0, 0), "(0,0)", pos="left", size="footnotesize")
    a.label((M * U, N * U), "(4,2)", pos="right", size="footnotesize")
    y = -0.45
    for k, s in enumerate(WORD):
        x = 0.25 + k * 0.3
        a.label((x, y), r"\mathrm{" + s + "}", pos="center", color="accent" if s == "E" else "ink")
        a.label((x, y - 0.22), str(k + 1), pos="center", color="muted", size="footnotesize")
    a.caption = "a path and its word"
    grid(b)
    for (i, j), n in COUNT.items():
        b.point((i * U, j * U), r=1.4, color="ink")
        b.label((i * U, j * U), str(n), pos="above right", size="footnotesize",
                color="accent" if (i, j) == (M, N) else "ink")
    b.caption = "the number of paths to each point"
