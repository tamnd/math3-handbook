"""S20, Chapter 1, fig:npt-sticks (exercises.md).

Triangles of side 1, 2, 3 and 4 made of matchsticks of length 1. The program lists the sticks of the triangle of
side n as the unit edges of the triangular grid, asserts the counts 3, 9, 18, 30, and the rule 3n(n + 1)/2.
"""
from math import sqrt

from mhb.figlib import FULL, figure

H = sqrt(3) / 2


def P(i, j):
    return (i + j / 2, j * H)


def sticks(n):
    out = []
    for i in range(n + 1):
        for j in range(n + 1 - i):
            if i + 1 + j <= n:
                out.append(((i, j), (i + 1, j)))          # along the base
                out.append(((i + 1, j), (i, j + 1)))      # up to the left
                out.append(((i, j), (i, j + 1)))          # up to the right
    return out


assert [len(sticks(n)) for n in range(1, 5)] == [3, 9, 18, 30]
assert all(len(sticks(n)) == 3 * n * (n + 1) // 2 for n in range(1, 10))
assert len(set(sticks(5))) == len(sticks(5))

GAP = 1.0
xs, x = [], 0.0
for n in range(1, 5):
    xs.append(x)
    x += n + GAP


@figure("s20-npt-sticks", size=(FULL * 0.85, 1.45), alt="Four triangles made of matchsticks. The first is one small triangle of 3 sticks. The others have sides of 2, 3 and 4 sticks and are filled with small triangles; they use 9, 18 and 30 sticks.")
def sticks_fig(c):
    for n, x0 in zip(range(1, 5), xs):
        for p, q in sticks(n):
            a, b = P(*p), P(*q)
            c.segment((x0 + a[0], a[1]), (x0 + b[0], b[1]), color="accent", width=1.6)
        c.text((x0 + n / 2, -0.45), f"side {n}", pos="center", size="footnotesize")
