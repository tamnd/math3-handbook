"""D7, Chapter 4, fig:szrl-weak. The graph of the opening, its approximation by five rectangles, and the sum of the
squares of the rest after each step.

Each step looks for sets X and Y with a large value |f(X, Y)|. The search starts with the positive part of one row, or
the negative part, and then takes in turn the best X for Y and the best Y for X until nothing changes. The best result
over all rows and both signs counts. The program checks the formula for the fall of the sum of squares.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from szrlkit import frame, matrix, opening, rect  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

G, GROUPS = opening()
ORDER = sum(GROUPS, [])
N = 60
F0 = [[float(G[u][v]) for v in ORDER] for u in ORDER]


def search(f):
    best = (0.0, [], [], 0.0)
    for sign in (1, -1):
        h = [[sign * x for x in row] for row in f]
        cols = [list(c) for c in zip(*h)]
        for u in range(N):
            ys = [v for v in range(N) if h[u][v] > 0]
            old = -1.0
            while ys:
                xs = [x for x in range(N) if sum(h[x][v] for v in ys) > 0]
                if not xs:
                    break
                ys = [v for v in range(N) if sum(cols[v][x] for x in xs) > 0]
                new = sum(h[x][v] for x in xs for v in ys)
                if new <= old + 1e-9:
                    break
                old = new
            if old > best[0] + 1e-9:
                best = (old, xs, ys, sign * old)
    return best


f = [row[:] for row in F0]
NORMS = [sum(x * x for row in f for x in row) / N ** 2]
CUTS = []
for t in range(5):
    size, xs, ys, value = search(f)
    c = value / (len(xs) * len(ys))
    for x in xs:
        for y in ys:
            f[x][y] -= c
    NORMS.append(sum(x * x for row in f for x in row) / N ** 2)
    CUTS.append((len(xs), len(ys), c, size / N ** 2))
    assert math.isclose(NORMS[-2] - NORMS[-1], value ** 2 / (len(xs) * len(ys)) / N ** 2)
S = [[F0[i][j] - f[i][j] for j in range(N)] for i in range(N)]
assert [round(x, 3) for x in NORMS] == [0.472, 0.249, 0.238, 0.226, 0.216, 0.208]
assert abs(NORMS[0] - 1700 / 3600) < 1e-12 and search(f)[0] / N ** 2 < 0.06

ALT = ("Left: the matrix of the graph with 60 vertices in the order of its groups, with nine visible blocks. Middle: a "
       "square of the same size with even shades of grey in blocks and stripes that follow the nine blocks. Right: a "
       "plot with six dots for the steps 0 to 5. The dots fall fast at first and then slowly.")


@figure("d7-szrl-weak", size=(FULL, 2.1), panels=3, alt=ALT)
def draw(a, b, c):
    matrix(a, G, ORDER, ORDER)
    for i in range(N):
        j = 0
        while j < N:
            k = j
            while k < N and abs(S[i][k] - S[i][j]) < 1e-9:
                k += 1
            low, right = max(0, N - i - 1.3), min(N, k + 0.3)       # the next regions cover the overlap: no seams
            b.region(rect(j, right, low, N - i), color="ink", k=1 - max(0.0, min(1.0, S[i][j])))
            j = k
    frame(a, 0, 60, 0, 60)
    frame(b, 0, 60, 0, 60)
    c.segment((0, 0), (62, 0), width=style.AXIS)
    c.segment((0, 0), (0, 60), width=style.AXIS)
    pts = [(4 + 11 * t, 120 * q) for t, q in enumerate(NORMS)]
    for t, (x, _) in enumerate(pts):
        c.tick((x, 0))
        c.label((x, 0), str(t), pos="below", size="footnotesize")
    for q in (0.1, 0.2, 0.3, 0.4, 0.5):
        c.tick((0, 120 * q), (1, 0))
        c.label((0, 120 * q), f"{q:g}", pos="left", size="footnotesize")
    c.curve(pts)
    for p in pts:
        c.point(p, color="accent", r=2.0)
