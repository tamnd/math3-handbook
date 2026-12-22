"""G7, Chapter 4, fig:vdim-ranks. The 2 x 3 matrices by rank, as nested sets.

The set of matrices of rank at most 1 is drawn as a cone, since t M has the same rank as M for t != 0. The program
computes the dimension of the tangent space of the map (B, C) -> BC at a sample point (the rank of its derivative) and
compares it with r(m + n - r).
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

M, N = 2, 3
rng = np.random.default_rng(7)
DIM = {0: 0}
for r in (1, 2):
    B, C = rng.integers(-5, 6, (M, r)).astype(float), rng.integers(-5, 6, (r, N)).astype(float)
    rows = [np.outer(np.eye(M)[i], C[j]).ravel() for i in range(M) for j in range(r)]
    rows += [np.outer(B[:, j], np.eye(N)[l]).ravel() for j in range(r) for l in range(N)]
    DIM[r] = int(np.linalg.matrix_rank(np.array(rows)))
    assert DIM[r] == r * (M + N - r)
assert DIM == {0: 0, 1: 4, 2: 6}

ALT = ("A box that stands for all matrices, of dimension 6. Inside it is a double cone, the matrices of rank at most 1, of "
       "dimension 4. Its vertex is a dot, the zero matrix, of dimension 0.")


@figure("g7-vdim-ranks", size=(WIDE * 0.72, 2.0), alt=ALT)
def ranks(c):
    c.view(-3.3, 6.2, -1.9, 1.9)
    c.rounded_rect(-3.2, -1.75, 3.2, 1.75, 0.2, color="ink", width=style.VECTOR)
    a = np.linspace(-np.pi / 2, np.pi / 2, 25)
    for s in (1, -1):
        right = [(s * (2.3 + 0.35 * np.cos(t)), 1.15 * np.sin(t)) for t in a]
        c.region([(0, 0)] + right, color="accent", k=0.8, edge="accent")
    c.point((0, 0), color="ink", r=2.4)
    for y, x, name, d in ((1.35, 3.2, r"\mathbb{A}^6", 6), (0.45, 2.45, r"\operatorname{rank} \le 1", 4),
                          (-0.75, 0, "0", 0)):
        c.label((3.75, y), rf"{name}, \quad \dim = {DIM[{6: 2, 4: 1, 0: 0}[d]]}", pos="right", size="footnotesize")
        c.segment((3.7, y), (x + 0.05, y if x else -0.05), color="muted", width=style.CONSTR)
