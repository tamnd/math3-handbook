"""N11, Chapter 7, fig:ecz-cubes. Stopping cubes of one function on the unit square at the heights 2 and 5.

The function has one value on each cell of a grid of 128 x 128 cells. The program checks the bounds
t < mean <= 4t, that no value above t is left outside, and that the cubes for 5 lie in the cubes for 2.
"""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

N = 128


def f(x, y):
    arc = abs(math.hypot(x - 0.1, y - 0.05) - 0.72)
    v = 0.25 + 4.5 * math.exp(-(arc / 0.022) ** 2) * (1 if 0.1 < math.atan2(y - 0.05, x - 0.1) < 1.45 else 0)
    return v + 0.055 / math.hypot(x - 0.27, y - 0.31) ** 1.5 + 0.03 / math.hypot(x - 0.84, y - 0.86) ** 1.5


G = [[f((i + 0.5) / N, (j + 0.5) / N) for j in range(N)] for i in range(N)]
S = [[0.0] * (N + 1) for _ in range(N + 1)]
for I in range(N):
    for J in range(N):
        S[I + 1][J + 1] = G[I][J] + S[I][J + 1] + S[I + 1][J] - S[I][J]


def mean(i, j, h):
    return (S[i + h][j + h] - S[i][j + h] - S[i + h][j] + S[i][j]) / h ** 2


def cubes(t):
    out, todo = [], [(0, 0, N)]
    while todo:
        i, j, side = todo.pop()
        h = side // 2
        for a, b in ((i, j), (i + h, j), (i, j + h), (i + h, j + h)):
            if mean(a, b, h) > t:
                out.append((a, b, h))
            elif h > 1:
                todo.append((a, b, h))
    return out


TWO, FIVE = cubes(2), cubes(5)
assert mean(0, 0, N) < 2 and len(TWO) > 10 and len(FIVE) > 10
for T, QS in ((2, TWO), (5, FIVE)):
    assert all(T < mean(*q) <= 4 * T for q in QS)
    COVER = {(i, j) for a, b, h in QS for i in range(a, a + h) for j in range(b, b + h)}
    assert all(G[i][j] <= T for i in range(N) for j in range(N) if (i, j) not in COVER)
for A, B, H in FIVE:
    assert any(a <= A and b <= B and A + H <= a + h and B + H <= b + h for a, b, h in TWO)

STEPS = (0.7, 1.2, 2.0, 3.5, 6.0)
SHADES = (None, 0.86, 0.72, 0.56, 0.38, 0.15)


def shade(i, j):
    v = mean(2 * i, 2 * j, 2)
    return sum(v > s for s in STEPS)


ALT = ("The unit square twice, with a function in shades of grey: dark spots at the lower left and the upper right, "
       "and a dark arc between them. (a) Squares of several sizes cover the dark parts of the spots and the arc; the "
       "pale rims of the spots stay outside. (b) Mostly much smaller squares that cover less, close around the "
       "centers of the spots and along the arc.")


@figure("n11-ecz-cubes", size=(FULL * 0.9, 2.5), panels=2, aspect="equal", alt=ALT)
def draw(one, two):
    m = N // 2
    for c, qs in ((one, TWO), (two, FIVE)):
        c.view(-0.02, 1.02, -0.02, 1.02)
        for j in range(m):
            i = 0
            while i < m:
                k, s = i, shade(i, j)
                while k < m and shade(k, j) == s:
                    k += 1
                if s:
                    c.path([(i / m, j / m), (k / m, j / m), (k / m, (j + 1) / m), (i / m, (j + 1) / m)], color=None,
                           closed=True, fill=tint("ink", SHADES[s]), layer=0)
                i = k
        for a, b, h in qs:
            c.path([(a / N, b / N), ((a + h) / N, b / N), ((a + h) / N, (b + h) / N), (a / N, (b + h) / N)],
                   color="accent", width=0.7, closed=True)
        c.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8, closed=True)
