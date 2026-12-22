"""N13, Chapter 4, fig:hcz-cubes. The decomposition of a function on the unit square at the height 1.

f is constant on the 1024 dyadic squares of side 1/32. Its value on the square with center c is
0.03/(|c - p|^2 + 0.005) + 1.25 exp(-14 |c - q|^2) - 0.1, or 0 if this is negative, with a sharp top at p = (0.36, 0.66) and a
wide hill around q = (0.68, 0.3). The program goes down from the unit square and stops at the first square whose mean is
above 1. It asserts parts 1 to 4 of thm:hcz-decomposition for these squares.
"""

import math

from mhb.figlib import FULL, figure

M, P, Q = 32, (0.36, 0.66), (0.68, 0.3)


def value(i, j):
    x, y = (i + 0.5) / M, (j + 0.5) / M
    v = 0.03 / ((x - P[0]) ** 2 + (y - P[1]) ** 2 + 0.005)
    return max(0.0, round(v + 1.25 * math.exp(-14 * ((x - Q[0]) ** 2 + (y - Q[1]) ** 2)) - 0.1, 3))


F = [[value(i, j) for j in range(M)] for i in range(M)]


def mean(i, j, s):
    return sum(F[a][b] for a in range(i, i + s) for b in range(j, j + s)) / s ** 2


def stopping(i=0, j=0, s=M):
    if mean(i, j, s) > 1:
        return [(i, j, s)]
    if s == 1:
        return []
    h = s // 2
    return [q for a in (0, h) for b in (0, h) for q in stopping(i + a, j + b, h)]


CUBES = stopping()
TOP = max(map(max, F))
G = [row[:] for row in F]
for i, j, s in CUBES:
    m = mean(i, j, s)
    assert 1 < m <= 4
    for a in range(i, i + s):
        for b in range(j, j + s):
            G[a][b] = m
assert len(CUBES) == 21 and {s for _, _, s in CUBES} == {1, 2, 4, 8}
assert mean(0, 0, M) < 1 and max(map(max, G)) <= 4
assert abs(sum(map(sum, F)) - sum(map(sum, G))) < 1e-9
assert sum(s * s for _, _, s in CUBES) <= sum(map(sum, F))

ALT = ("Two unit squares in shades of gray. Left: a function with a small dark spot at the upper left and a wide gray hill "
       "at the lower right, with the outlines of the stopping squares: one large square over the spot, another on the "
       "hill, and small ones along their edges. Right: the good part, which has one gray level on each stopping square and "
       "equals f outside.")


def tone(v):
    return round(0.96 - 0.88 * round(16 * math.sqrt(v / TOP)) / 16, 3)


def paint(c, H):
    for j in range(M):
        i = 0
        while i < M:
            e = i
            while e < M and tone(H[e][j]) == tone(H[i][j]):
                e += 1
            if tone(H[i][j]) < 0.96:
                t = min(1, (j + 1.05) / M)  # rows overlap a little
                c.region([(i / M, j / M), (e / M, j / M), (e / M, t), (i / M, t)], color="ink", k=tone(H[i][j]))
            i = e


@figure("n13-hcz-cubes", size=(FULL * 0.95, 2.55), panels=2, share=True, alt=ALT)
def cubes(f, g):
    for c, H, name in ((f, F, r"$f$ and the squares $Q_k$"), (g, G, r"$g$")):
        paint(c, H)
        for i, j, s in CUBES:
            c.polygon([(i / M, j / M), ((i + s) / M, j / M), ((i + s) / M, (j + s) / M), (i / M, (j + s) / M)],
                      color="accent", width=0.8)
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8)
        c.caption = name
