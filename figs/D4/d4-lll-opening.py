"""D4, Chapter 5, fig:lll-opening. A 4-uniform hypergraph in which each edge meets two others, with a proper 2-coloring.

The hypergraph has the 24 vertices 0, ..., 23 on a circle and the 8 edges E_i = {3i, 3i + 1, 3i + 2, 3i + 3}, with
the numbers mod 24. Each edge meets the edge before it and the edge after it in one vertex. The method: the program
colors the vertices by the resampling algorithm (alg:lll-hypergraph-coloring) with the generator random.Random(1):
it colors each vertex at random, and while some edge is monochromatic it colors the vertices of the first such edge
again. The program checks that each edge meets exactly 2 others, that the union bound gives 8 * 2^(-3) = 1, not less
than 1, that the symmetric condition fails, e * (1/8) * 3 > 1, that the general condition holds with x = 1/3,
1/8 <= (1/3)(2/3)^2 = 4/27, that the run needs exactly 1 resampling, and that the coloring is proper.
"""

import math
import random

from mhb.figlib import FULL, figure, style

N, M, K = 24, 8, 4
EDGES = [[(3 * i + j) % N for j in range(K)] for i in range(M)]
MEETS = [[j for j in range(M) if j != i and set(EDGES[i]) & set(EDGES[j])] for i in range(M)]
assert all(len(m) == 2 for m in MEETS)
P = 2.0 ** (1 - K)
assert M * P == 1.0
assert math.e * P * 3 > 1
assert P <= (1 / 3) * (2 / 3) ** 2 and abs((1 / 3) * (2 / 3) ** 2 - 4 / 27) < 1e-15


def mono(e, x):
    return len({x[v] for v in e}) == 1


def resample(rng):
    x = [rng.randrange(2) for _ in range(N)]
    steps = 0
    while True:
        bad = next((e for e in EDGES if mono(e, x)), None)
        if bad is None:
            return x, steps
        for v in bad:
            x[v] = rng.randrange(2)
        steps += 1


X, STEPS = resample(random.Random(1))
assert STEPS == 1
assert not any(mono(e, X) for e in EDGES)


def angle(v):
    return math.pi / 2 - 2 * math.pi * v / N


def at(v, r=1.0):
    return (r * math.cos(angle(v)), r * math.sin(angle(v)))


ALT = ("A ring of 24 dots on a circle, colored in two colors. Eight bands each hold four consecutive dots, and two "
       "neighboring bands share one dot, so each band meets two others. No band has all its four dots in one color.")


@figure("d4-lll-opening", size=(FULL, 2.4), alt=ALT)
def opening(c):
    w, d = 0.09, 0.09
    for i, e in enumerate(EDGES):
        r = 1.0 + (0.03 if i % 2 else -0.03)
        a0, a1 = angle(e[0]) + d, angle(e[0]) - 2 * math.pi * 3 / N - d
        n = 24
        outer = [((r + w) * math.cos(a0 + (a1 - a0) * t / n), (r + w) * math.sin(a0 + (a1 - a0) * t / n))
                 for t in range(n + 1)]
        inner = [((r - w) * math.cos(a1 + (a0 - a1) * t / n), (r - w) * math.sin(a1 + (a0 - a1) * t / n))
                 for t in range(n + 1)]
        c.path(outer + inner, color="muted", width=style.CTRL, closed=True)
        mid = angle(e[0]) - 2 * math.pi * 1.5 / N
        c.label((1.32 * math.cos(mid), 1.32 * math.sin(mid)), f"E_{{{i + 1}}}", pos="center", size="footnotesize")
    for v in range(N):
        c.point(at(v), color="series1" if X[v] == 0 else "series2", r=2.3)
