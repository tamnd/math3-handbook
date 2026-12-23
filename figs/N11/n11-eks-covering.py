"""N11, Chapter 10, fig:eks-covering. The covering lemma for one set E in the unit square, with d = 1/2.

E is a union of cells of a grid of 64 x 64. The program finds the largest dyadic cubes in which E has more than the part
1/2, draws them and their predecessors, and checks that |E| <= |G|/2 for the union G of the predecessors.
"""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

N = 64
D = 0.5


def inside(x, y):
    a = (x - 0.27) ** 2 + (y - 0.70) ** 2 < 0.15 ** 2
    b = abs(math.hypot(x - 0.55, y - 0.10) - 0.33) < 0.034 and x > 0.5
    c = (x - 0.80) ** 2 / 0.09 ** 2 + (y - 0.80) ** 2 / 0.045 ** 2 < 1
    return a or b or c


E = [[inside((i + 0.5) / N, (j + 0.5) / N) for j in range(N)] for i in range(N)]


def part(i, j, h):
    return sum(E[a][b] for a in range(i, i + h) for b in range(j, j + h)) / h ** 2


CUBES, TODO = [], [(0, 0, N)]
assert part(0, 0, N) <= D
while TODO:
    I, J, S = TODO.pop()
    H = S // 2
    for q in ((I, J, H), (I + H, J, H), (I, J + H, H), (I + H, J + H, H)):
        if part(*q) > D:
            CUBES.append(q)
        elif H > 1:
            TODO.append(q)
PARENTS = {(i // (2 * h) * 2 * h, j // (2 * h) * 2 * h, 2 * h) for i, j, h in CUBES}
assert all(part(*p) <= D for p in PARENTS)
COVER = {(a, b) for i, j, h in CUBES for a in range(i, i + h) for b in range(j, j + h)}
G = {(a, b) for i, j, h in PARENTS for a in range(i, i + h) for b in range(j, j + h)}
SIZE = sum(map(sum, E))
assert all((a, b) in COVER for a in range(N) for b in range(N) if E[a][b])
assert SIZE <= D * len(G) and COVER <= G

ALT = ("(a) A square with three dark regions: a disk, an arc and a small ellipse. (b) The same square with a light "
       "region made of squares that contains the dark regions, and small outlined squares close around the dark regions.")


def box(i, j, h):
    return [(i / N, j / N), ((i + h) / N, j / N), ((i + h) / N, (j + h) / N), (i / N, (j + h) / N)]


def runs(test):
    """The longest blocks i <= x < k of numbers below N for which the test is true."""
    i = 0
    while i < N:
        k = i
        while k < N and test(k):
            k += 1
        if k > i:
            yield i / N, k / N
        i = k + 1


def cells(c, test, fill):
    """Fill the cells row by row. Thin strips over the lines between two rows hide the light seams."""
    strips = [(a, b, j / N, (j + 1) / N) for j in range(N) for a, b in runs(lambda i: test(i, j))]
    strips += [(a, b, j / N - 0.004, j / N + 0.004) for j in range(1, N)
               for a, b in runs(lambda i: test(i, j) and test(i, j - 1))]
    for a, b, low, high in strips:
        c.path([(a, low), (b, low), (b, high), (a, high)], color=None, closed=True, fill=fill, layer=0)


@figure("n11-eks-covering", size=(FULL * 0.9, 2.5), panels=2, aspect="equal", alt=ALT)
def draw(one, two):
    for c in (one, two):
        c.view(-0.02, 1.02, -0.02, 1.02)
    cells(two, lambda i, j: (i, j) in G, tint("accent", 0.82))
    for c in (one, two):
        cells(c, lambda i, j: E[i][j], tint("ink", 0.45))
        c.path(box(0, 0, N), color="ink", width=0.8, closed=True)
    for q in CUBES:
        two.path(box(*q), color="accent", width=0.8, closed=True)
