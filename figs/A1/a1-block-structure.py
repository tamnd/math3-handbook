"""A1, Chapter 3, fig:block-structure. A product of two 2 by 2 block matrices.

A is 5 by 4 with its rows cut 2 + 3 and its columns cut 3 + 1; B is 4 by 4 with its rows cut 3 + 1 (the cut of the
columns of A) and its columns cut 3 + 1. (a) A B = AB with the cuts, and A11, B11 and the block (AB)11 that they feed
tinted. (b) (AB)11 = A11 B11 + A12 B21, a 2 by 3 block. The method: the program computes the product of two random
integer matrices with these cuts entry by entry and by blocks, and checks that the two agree, then draws the shapes
from the sizes.
"""

import random

from c3kit import bracket, mul

from mhb.figlib import FULL, figure, style

ROWS_A, COLS_A, COLS_B = (2, 3), (3, 1), (3, 1)
rng = random.Random(3)
MA = [[rng.randint(-4, 4) for _ in range(sum(COLS_A))] for _ in range(sum(ROWS_A))]
MB = [[rng.randint(-4, 4) for _ in range(sum(COLS_B))] for _ in range(sum(COLS_A))]


def cut(sizes):
    out, s = [], 0
    for n in sizes:
        out.append(range(s, s + n))
        s += n
    return out


def blk(M, rows, cols):
    return [[M[i][j] for j in cols] for i in rows]


RA, KA, CB = cut(ROWS_A), cut(COLS_A), cut(COLS_B)
P = mul(MA, MB)
for I, ri in enumerate(RA):
    for J, cj in enumerate(CB):
        terms = [mul(blk(MA, ri, KA[K]), blk(MB, KA[K], cj)) for K in range(2)]
        assert blk(P, ri, cj) == [[terms[0][i][j] + terms[1][i][j] for j in range(len(cj))] for i in range(len(ri))]


def table(c, rows, cols, at, tint_block=None, names=None, cutcolor="ink"):
    """A table of sum(rows) by sum(cols) cells with its corner at `at`, cut into blocks; the block tint_block = (I, J)
    is tinted and carries its name."""
    x0, y0 = at
    n, m = sum(cols), sum(rows)
    ys = [y0 - sum(rows[:I]) for I in range(len(rows) + 1)]
    xs = [x0 + sum(cols[:J]) for J in range(len(cols) + 1)]
    for i in range(m + 1):
        c.path([(x0, y0 - i), (x0 + n, y0 - i)], color="light", width=style.GRID, layer=0)
    for j in range(n + 1):
        c.path([(x0 + j, y0), (x0 + j, y0 - m)], color="light", width=style.GRID, layer=0)
    for I in range(len(rows)):
        for J in range(len(cols)):
            box = [(xs[J], ys[I]), (xs[J + 1], ys[I]), (xs[J + 1], ys[I + 1]), (xs[J], ys[I + 1])]
            if (I, J) == tint_block:
                c.region(box, color="accent", k=0.7)
            c.polygon(box, color="ink", width=style.CTRL)
            if names and (I, J) == tint_block:
                c.label(((xs[J] + xs[J + 1]) / 2, (ys[I] + ys[I + 1]) / 2), f"{names}_{{{I + 1}{J + 1}}}",
                        pos="center")
    bracket(c, x0, y0, n, m)
    return xs, ys


ALT = ("(a) Grid A, 5 by 4, cut after row 2 and column 3, marked 3 and 1 above; grid B, 4 by 4, cut after row 3 and "
       "column 3, marked 3 and 1 at the left; grid AB, cut like A. The top-left blocks A11, B11 and (AB)11 are "
       "shaded. (b) The shaded (AB)11, 2 by 3, = A11, 2 by 3, times B11, 3 by 3, + A12, 2 by 1, times B21, 1 by 3.")


@figure("a1-block-structure", size=(FULL, 2.4), panels=2, ratios=(1.25, 1), alt=ALT)
def block_structure(a, b):
    xs, _ = table(a, ROWS_A, COLS_A, (0, 0), (0, 0), "A")
    for J in range(2):
        a.label(((xs[J] + xs[J + 1]) / 2, 0), str(COLS_A[J]), pos="above", color="accent")
    _, ys = table(a, COLS_A, COLS_B, (5.4, 0.5), (0, 0), "B")
    for I in range(2):
        a.label((5.4, (ys[I] + ys[I + 1]) / 2), str(COLS_A[I]), pos="left", color="accent")
    a.label((10.0, -2.5), "=", pos="center")
    table(a, ROWS_A, COLS_B, (10.6, 0), (0, 0), "(AB)")
    a.caption = "the cuts match"
    # (b): (AB)11 = A11 B11 + A12 B21, as shapes of the right sizes
    m, k, l, n = ROWS_A[0], COLS_A[0], COLS_A[1], COLS_B[0]
    table(b, [m], [n], (0, 0), (0, 0))
    b.label((n + 0.5, -m / 2), "=", pos="center")
    table(b, [m], [k], (n + 1, 0))
    table(b, [k], [n], (n + k + 1.4, 0.5))
    b.label((2 * n + k + 1.9, -m / 2), "+", pos="center")
    table(b, [m], [l], (2 * n + k + 2.4, 0))
    table(b, [l], [n], (2 * n + k + l + 2.8, 0))
    b.label((n / 2, 0), r"(AB)_{11}", pos="above")
    b.label((n + 1 + k / 2, 0), r"A_{11}", pos="above")
    b.label((n + k + 1.4 + n / 2, 0.5), r"B_{11}", pos="above")
    b.label((2 * n + k + 2.4 + l / 2, 0), r"A_{12}", pos="above")
    b.label((2 * n + k + l + 2.8 + n / 2, 0), r"B_{21}", pos="above")
    b.caption = "one block of the product"
