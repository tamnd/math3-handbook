"""A8, Chapter 1, fig:rgal-regular. The regular representation of S_3 as six permutation matrices and as one grid.

The elements of S_3 are the permutations of 1, 2, 3, listed as 1, r, r^2, s_1, s_2, s_3 with r = (1 2 3) and
s_i the transposition that keeps i. The regular representation sends g to the 6 x 6 matrix with a 1 in row gx and
column x. The program checks that this is a homomorphism, that the trace is 6 at 1 and 0 elsewhere, and that the six
matrices cover each cell of the grid exactly once: the cell (y, x) belongs to the element y x^{-1}.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure


def mul(g, h):
    return tuple(g[h[i]] for i in range(3))


def inv(g):
    out = [0, 0, 0]
    for i in range(3):
        out[g[i]] = i
    return tuple(out)


E = (0, 1, 2)
R = (1, 2, 0)
S1 = (0, 2, 1)
G = [E, R, mul(R, R), S1, mul(S1, R), mul(R, S1)]
NAMES = ["1", "r", "r^2", "s_1", "s_2", "s_3"]
COLORS = ["ink", "series1", "series2", "series3", "series4", "series5"]
assert len(set(G)) == 6 and all(mul(g, h) in G for g in G for h in G)
assert [g[i] == i for g in G[3:] for i in range(3)].count(True) == 3


def reg(g):
    m = np.zeros((6, 6), int)
    for j, x in enumerate(G):
        m[G.index(mul(g, x)), j] = 1
    return m


for g, h in itertools.product(G, repeat=2):
    assert (reg(mul(g, h)) == reg(g) @ reg(h)).all()
assert [int(np.trace(reg(g))) for g in G] == [6, 0, 0, 0, 0, 0]
assert (sum(reg(g) for g in G) == 1).all()
for (a, y), (b, x) in itertools.product(enumerate(G), repeat=2):
    assert reg(mul(y, inv(x)))[a, b] == 1

ALT = ("Left: six small six by six grids in two rows, one for each element of S 3, each with six squares filled in "
       "the color of that element, in row g x and column x. Right: one large grid in which every square is filled, "
       "the square in row y and column x in the color of y times x inverse and labeled with that element.")


def grid(c, x0, y0, h, n=6):
    for i in range(n + 1):
        c.segment((x0 + i * h, y0), (x0 + i * h, y0 - n * h), color="light", width=0.4)
        c.segment((x0, y0 - i * h), (x0 + n * h, y0 - i * h), color="light", width=0.4)


def cell(c, x0, y0, h, row, col, color):
    x, y = x0 + col * h, y0 - row * h
    c.polygon([(x, y), (x + h, y), (x + h, y - h), (x, y - h)], fill=color, color=color, width=0.3)


@figure("a8-rgal-regular", size=(FULL, 2.4), alt=ALT)
def regular(c):
    h = 0.24
    for k, g in enumerate(G):
        x0, y0 = 2.0 * (k % 3), 1.75 - 2.25 * (k // 3)
        m = reg(g)
        for row, col in zip(*np.nonzero(m)):
            cell(c, x0, y0, h, row, col, COLORS[k])
        grid(c, x0, y0, h)
        c.label((x0 + 3 * h, y0 + 0.3), NAMES[k], pos="center", color=COLORS[k], size="footnotesize")
    H = 0.62
    x0, y0 = 7.6, 1.85
    for a, y in enumerate(G):
        for b, x in enumerate(G):
            k = G.index(mul(y, inv(x)))
            cell(c, x0, y0, H, a, b, f"{COLORS[k]}!30")
            c.label((x0 + (b + 0.5) * H, y0 - (a + 0.5) * H), NAMES[k], pos="center", size="scriptsize")
        c.label((x0 - 0.3, y0 - (a + 0.5) * H), NAMES[a], pos="center", size="scriptsize", color="muted")
        c.label((x0 + (a + 0.5) * H, y0 + 0.3), NAMES[a], pos="center", size="scriptsize", color="muted")
    grid(c, x0, y0, H)
    c.label((x0 - 0.75, y0 - 3 * H), "y", pos="center", size="footnotesize", color="muted")
    c.label((x0 + 3 * H, y0 + 0.7), "x", pos="center", size="footnotesize", color="muted")
