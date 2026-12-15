"""A2, Chapter 11, fig:tp-strassen-products. Strassen's seven products, one row each.

Row k shows M_k = (sum of blocks of A)(sum of blocks of B) and where M_k goes in C: each 2 x 2 grid is a block matrix,
a cell with + takes the block with sign +1, a cell with - takes it with sign -1, and an empty cell does not take it.
The program checks the seven rows against the matrix multiplication tensor: for all blocks (i, j) of A, (j', l) of B
and (i', l') of C, the sum over k of U_k[i, j] V_k[j', l] W_k[i', l'] is 1 when j = j', i = i', l = l' and 0
otherwise. This is the identity of prop:tp-strassen, and it holds over any ring.
"""

from mhb.figlib import FULL, figure, style, tint

# U_k, V_k, W_k as {(row, col): sign} for the blocks of A, B and C.
ROWS = [
    ({(0, 0): 1, (1, 1): 1}, {(0, 0): 1, (1, 1): 1}, {(0, 0): 1, (1, 1): 1}),
    ({(1, 0): 1, (1, 1): 1}, {(0, 0): 1}, {(1, 0): 1, (1, 1): -1}),
    ({(0, 0): 1}, {(0, 1): 1, (1, 1): -1}, {(0, 1): 1, (1, 1): 1}),
    ({(1, 1): 1}, {(1, 0): 1, (0, 0): -1}, {(0, 0): 1, (1, 0): 1}),
    ({(0, 0): 1, (0, 1): 1}, {(1, 1): 1}, {(0, 0): -1, (0, 1): 1}),
    ({(1, 0): 1, (0, 0): -1}, {(0, 0): 1, (0, 1): 1}, {(1, 1): 1}),
    ({(0, 1): 1, (1, 1): -1}, {(1, 0): 1, (1, 1): 1}, {(0, 0): 1}),
]
CELLS = [(i, j) for i in range(2) for j in range(2)]
for (i, j) in CELLS:
    for (jj, l) in CELLS:
        for (ii, ll) in CELLS:
            s = sum(u.get((i, j), 0) * v.get((jj, l), 0) * w.get((ii, ll), 0) for u, v, w in ROWS)
            assert s == (1 if (j == jj and i == ii and l == ll) else 0), (i, j, jj, l, ii, ll)

ALT = ("Seven rows, M1 to M7. Each row has three small two by two grids for A, B and C. Shaded cells carry a plus or "
       "minus sign. For example the row M1 has plus in the two diagonal cells of A, the two diagonal cells of B and "
       "the two diagonal cells of C, because M1 = (A11 + A22)(B11 + B22) is added to C11 and to C22.")

CELL = 0.36


def grid(c, x0, y0, signs):
    for (i, j) in CELLS:
        x, y = x0 + j * CELL, y0 - i * CELL
        s = signs.get((i, j), 0)
        f = tint("accent", 0.6) if s > 0 else tint("muted", 0.75) if s < 0 else None
        c.polygon([(x, y), (x + CELL, y), (x + CELL, y - CELL), (x, y - CELL)], fill=f, color="muted",
                  width=style.GRID)
        if s:
            c.label((x + CELL / 2, y - CELL / 2), "+" if s > 0 else "-", pos="center", size="scriptsize")
    c.polygon([(x0, y0), (x0 + 2 * CELL, y0), (x0 + 2 * CELL, y0 - 2 * CELL), (x0, y0 - 2 * CELL)], color="ink",
              width=style.AXIS)


@figure("a2-tp-strassen-products", size=(FULL, 2.2), alt=ALT)
def strassen_products(c):
    step, colw = 1.0, 3.6
    for k, (u, v, w) in enumerate(ROWS):
        col, row = divmod(k, 4)
        x0, y0 = col * (colw + 0.8), -row * step
        c.label((x0, y0 - CELL), f"M_{k + 1}", pos="left")
        grid(c, x0 + 0.1, y0, u)
        grid(c, x0 + 1.1, y0, v)
        c.arrow((x0 + 1.95, y0 - CELL), (x0 + 2.45, y0 - CELL), width=style.CTRL)
        grid(c, x0 + 2.6, y0, w)
        if row == 0:
            for dx, name in ((0.1, "A"), (1.1, "B"), (2.6, "C")):
                c.label((x0 + dx + CELL, y0 + 0.05), name, pos="above", size="footnotesize")
