"""D4, Chapter 6, fig:drch-ramsey. A monochromatic cube in a random 2-coloring of the edges of K_10.

The program colors each edge of K_10 red or blue with probability 1/2 each, with random.Random(SEED). The method: it
searches by backtracking for an injective map of the vertices of Q_3 (the words 0..7, adjacent when they differ in
one bit) into the vertices of K_10, such that all 12 cube edges go to edges of one color. It checks that the search
finds a copy, that the copy has 8 distinct vertices, and that all its 12 edges have the color the program reports.
Panel (a) shows the coloring, panel (b) the copy of Q_3 on the same vertex positions.
"""

import math
import random

from mhb.figlib import FULL, figure, style

N, SEED = 10, 1
rng = random.Random(SEED)
COLOR = {}
for i in range(N):
    for j in range(i + 1, N):
        COLOR[(i, j)] = rng.randrange(2)


def col(i, j):
    return COLOR[(min(i, j), max(i, j))]


CUBE_EDGES = [(x, x ^ (1 << b)) for x in range(8) for b in range(3) if x < x ^ (1 << b)]
assert len(CUBE_EDGES) == 12


def search(c):
    f = [None] * 8

    def go(x):
        if x == 8:
            return True
        for v in range(N):
            if v in f[:x]:
                continue
            if all(col(f[y], v) == c for y in range(x) if (x ^ y) & ((x ^ y) - 1) == 0):
                f[x] = v
                if go(x + 1):
                    return True
        f[x] = None
        return False

    return list(f) if go(0) else None


FOUND = None
for c in (0, 1):
    FOUND = search(c)
    if FOUND:
        MONO = c
        break
assert FOUND is not None and len(set(FOUND)) == 8
assert all(col(FOUND[x], FOUND[y]) == MONO for x, y in CUBE_EDGES)
NRED = sum(1 for v in COLOR.values() if v == 0)
assert NRED == 23 and MONO == 1


def pos(v):
    ang = math.pi / 2 - 2 * math.pi * v / N
    return (math.cos(ang), math.sin(ang))


SER = ["series1", "series2"]
ALT = ("Two drawings of ten dots on a circle. (a) All 45 edges, 23 drawn solid in one color and 22 dashed "
       "in the other. (b) Twelve edges of one color that form a cube on eight of the dots, drawn thick and "
       "dashed; the two dots not used are gray.")


@figure("d4-drch-ramsey", size=(FULL, 2.6), panels=2, alt=ALT)
def ramsey(a, b):
    for (i, j), c in COLOR.items():
        a.segment(pos(i), pos(j), color=SER[c], width=style.CTRL, dash="solid" if c == 0 else "dashed")
    for v in range(N):
        a.point(pos(v), color="ink", r=2.0)
    a.caption = r"a coloring of $K_{10}$ (seed %d)" % SEED
    for (i, j), c in COLOR.items():
        b.segment(pos(i), pos(j), color="light", width=style.CTRL)
    for x, y in CUBE_EDGES:
        b.segment(pos(FOUND[x]), pos(FOUND[y]), color=SER[MONO], width=style.CURVE * 1.6,
                  dash="solid" if MONO == 0 else "dashed")
    for v in range(N):
        on = v in FOUND
        b.point(pos(v), color="ink" if on else "muted", r=2.2 if on else 1.6)
    b.caption = r"a monochromatic $Q_3$"
