"""A1, Chapter 13, fig:svd-factors. The shapes of U, Sigma and V^T for a tall, a square and a wide matrix of rank r.

Each row draws A = U Sigma V^T as blocks of the true sizes: m x m, m x n and n x n. Tall: m = 6, n = 4, r = 3.
Square: m = n = 4, r = 4. Wide: m = 3, n = 5, r = 3. In U the first r columns are dark (they span C(A)) and the rest
light (N(A^T)); in V^T the first r rows are dark (C(A^T)) and the rest light (N(A)). In Sigma the r diagonal cells
sigma_1, ..., sigma_r are dark and every other entry is 0. The method: for each shape the program builds a random
matrix of that rank, checks with numpy that its SVD has exactly r nonzero singular values and the block sizes drawn.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style, tint

CASES = [("tall", 6, 4, 3), ("square", 4, 4, 4), ("wide", 3, 5, 3)]
rng = np.random.default_rng(13)
for _, m, n, r in CASES:
    M = rng.standard_normal((m, r)) @ rng.standard_normal((r, n))
    U, s, Vt = np.linalg.svd(M)
    assert U.shape == (m, m) and Vt.shape == (n, n) and int((s > 1e-10 * s[0]).sum()) == r
H = 0.22          # the side of one cell
DARK, LIGHT = tint("accent", 0.55), tint("accent", 0.88)
ALT = ("Three rows of block pictures A = U Sigma V transpose: a tall, a square and a wide matrix. In U the first r "
       "columns are dark, in V transpose the first r rows are dark, and Sigma has r dark cells on its diagonal.")


def block(c, x, top, rows, cols, dark, light=LIGHT):
    """A rows x cols block with its top left corner at (x, top); dark(i, j) tells which cells are dark, and the
    other cells get the colour light (None: white)."""
    for i in range(rows):
        for j in range(cols):
            col = DARK if dark(i, j) else light
            if col is None:
                continue
            x0, y0 = x + j * H, top - (i + 1) * H
            c.path([(x0, y0), (x0 + H, y0), (x0 + H, y0 + H), (x0, y0 + H)], color=col, width=0.1, closed=True,
                   fill=col)
    c.path([(x, top), (x + cols * H, top), (x + cols * H, top - rows * H), (x, top - rows * H)], color="ink",
           width=style.CTRL, closed=True)
    return x + cols * H


@figure("a1-svd-factors", size=(WIDE, 3.0), alt=ALT)
def factors(c):
    c.view(-0.1, 5.4, 0.0, 4.5)
    tops = [4.45, 2.75, 1.4]
    for (name, m, n, r), top in zip(CASES, tops):
        mid = top - m * H / 2
        c.text((0.25, mid), name, pos="center", size="footnotesize")
        x = block(c, 0.8, top, m, n, lambda i, j: True)
        c.label((0.8 + n * H / 2, top - m * H), "A", pos="below", size="scriptsize")
        c.label((x + 0.17, mid), "=", pos="center")
        x0 = x + 0.34
        x = block(c, x0, top, m, m, lambda i, j: j < r)
        c.label(((x0 + x) / 2, top - m * H), "U", pos="below", size="scriptsize")
        x0 = x + 0.12
        x = block(c, x0, top, m, n, lambda i, j: i == j and i < r, light=None)
        c.label(((x0 + x) / 2, top - m * H), r"\Sigma", pos="below", size="scriptsize")
        x0 = x + 0.12
        x = block(c, x0, top, n, n, lambda i, j: i < r)
        c.label(((x0 + x) / 2, top - n * H), r"V^{\mathsf T}", pos="below", size="scriptsize")
