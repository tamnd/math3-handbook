"""A4, Chapter 10, fig:canf-ranks. The ranks r_k of (A - 2I)^k for A = [[0, 1, -1, 0], [-2, 3, -1, 0], [2, -1, 3, 0],
[1, 1, -1, -1]].

The ranks for k = 0, 1, 2, 3 are 4, 2, 1, 1, and the drops 2, 1, 0 count the Jordan blocks for the eigenvalue 2 of
size at least 1, 2 and 3. So there are two blocks, of sizes 2 and 1. The method: the program computes the ranks with
numpy on integer matrices, checks them, checks the ranks 4, 3, 3 of (A + I)^k for the eigenvalue -1, and checks the
characteristic polynomial (x - 2)^3 (x + 1).
"""

import numpy as np

from mhb.figlib import FULL, figure, style

A = np.array([[0, 1, -1, 0], [-2, 3, -1, 0], [2, -1, 3, 0], [1, 1, -1, -1]])
I4 = np.eye(4, dtype=int)
R = [np.linalg.matrix_rank(np.linalg.matrix_power(A - 2 * I4, k)) for k in range(4)]
assert R == [4, 2, 1, 1]
assert [np.linalg.matrix_rank(np.linalg.matrix_power(A + I4, k)) for k in range(3)] == [4, 3, 3]
assert [round(a) for a in np.poly(A)] == [1, -5, 6, 4, -8]               # (x - 2)^3 (x + 1)
DROPS = [R[k - 1] - R[k] for k in range(1, 4)]
assert DROPS == [2, 1, 0]

ALT = ("A bar chart with four bars over k = 0, 1, 2, 3, of heights 4, 2, 1 and 1, the ranks of (A minus 2 I) to the "
       "k. Between neighbouring bars a number gives the drop, 2, 1 and 0, with a dashed line of that length beside "
       "the 2 and the 1.")

W, H = 0.5, 0.35


@figure("a4-canf-ranks", size=(FULL * 0.7, 2.2), alt=ALT)
def ranks(c):
    c.segment((-0.3, 0), (4 * 0.9, 0), color="ink", width=style.AXIS)
    for k, r in enumerate(R):
        x = k * 0.9
        c.region([(x, 0), (x + W, 0), (x + W, r * H), (x, r * H)], color="accent", edge="accent")
        c.label((x + W / 2, r * H), f"r_{k} = {r}", pos="above", size="footnotesize")
        c.label((x + W / 2, 0), f"k = {k}", pos="below", size="footnotesize", color="muted")
    for k, d in enumerate(DROPS, start=1):
        x0, x1 = (k - 1) * 0.9 + W, k * 0.9
        y0, y1 = R[k - 1] * H, R[k] * H
        xm = (x0 + x1) / 2
        c.segment((xm, y1), (xm, y0), color="muted", width=style.CONSTR, dash="dashed")
        c.label((xm, (y0 + y1) / 2 if d else y0 + 0.02), str(d), pos="right" if d else "above", size="scriptsize",
                color="accent")
