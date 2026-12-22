"""A9, Chapter 6, fig:rtsp-orthogonality. The matrix of the Killing form of sl_3 in opposite pairs of root vectors.

The program computes tr(ad x ad y) for all pairs of the basis H_1, H_2, E_12, E_21, E_23, E_32, E_13, E_31 and checks
that it is 6 tr(xy), and that all entries outside the four blocks of size 2 are 0.
"""

from mhb.figlib import FULL, figure, tint


def unit(i, j):
    return tuple(tuple(int((a, b) == (i, j)) for b in range(3)) for a in range(3))


def comb(p, x, q, y):
    return tuple(tuple(p * x[a][b] + q * y[a][b] for b in range(3)) for a in range(3))


def mul(x, y):
    return tuple(tuple(sum(x[a][k] * y[k][b] for k in range(3)) for b in range(3)) for a in range(3))


def bracket(x, y):
    return comb(1, mul(x, y), -1, mul(y, x))


OFF = [(0, 1), (1, 0), (1, 2), (2, 1), (0, 2), (2, 0)]
BASIS = [comb(1, unit(0, 0), -1, unit(1, 1)), comb(1, unit(1, 1), -1, unit(2, 2))] + [unit(i, j) for i, j in OFF]


def coords(x):
    return [x[0][0], x[0][0] + x[1][1]] + [x[i][j] for i, j in OFF]


def kappa(x, y):
    return sum(coords(bracket(x, bracket(y, b)))[k] for k, b in enumerate(BASIS))


K = [[kappa(x, y) for y in BASIS] for x in BASIS]
for a, x in enumerate(BASIS):
    for b, y in enumerate(BASIS):
        assert K[a][b] == 6 * sum(mul(x, y)[i][i] for i in range(3))
        assert a // 2 == b // 2 or K[a][b] == 0
assert [K[0][0], K[0][1], K[1][1], K[2][2], K[2][3]] == [12, -6, 12, 0, 6]
NAMES = ["H_1", "H_2"] + [f"E_{{{i + 1}{j + 1}}}" for i, j in OFF]

ALT = ("An eight by eight matrix with rows and columns H_1, H_2, E_12, E_21, E_23, E_32, E_13, E_31. Four blocks of size "
       "two along the diagonal are shaded. The first holds 12, -6, -6, 12. Each of the other three holds 0, 6, 6, 0. All "
       "cells outside the blocks are empty, for the value 0.")


@figure("a9-rtsp-orthogonality", size=(FULL, 3.0), alt=ALT)
def orthogonality(c):
    s = 0.5
    for a in range(8):
        c.label((-0.05, -(a + 0.5) * s), NAMES[a], pos="left", size="footnotesize")
        c.label(((a + 0.5) * s, 0.02), NAMES[a], pos="above", size="footnotesize")
        for b in range(8):
            x, y = b * s, -a * s
            block = a // 2 == b // 2
            fill = tint("accent", 0.65 if a < 2 else 0.82) if block else "white"
            c.polygon([(x, y), (x + s, y), (x + s, y - s), (x, y - s)], fill=fill, color="muted", width=0.4)
            if block:
                c.label((x + s / 2, y - s / 2), str(K[a][b]), pos="center", size="footnotesize")
    for k in range(4):
        x = 2 * k * s
        c.polygon([(x, -x), (x + 2 * s, -x), (x + 2 * s, -x - 2 * s), (x, -x - 2 * s)], color="accent", width=1.0)
