"""A9, Chapter 5, fig:ssla-opening. The matrices of h and e on the module V(3) of sl_2.

The program builds the matrices of e, h and f from the rules for v_0, ..., v_3 and checks [e, f] = h and e^4 = 0.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

M = 3
H = np.diag([M - 2 * i for i in range(M + 1)])
E = np.zeros((M + 1, M + 1), dtype=int)
F = np.zeros((M + 1, M + 1), dtype=int)
for i in range(M):
    E[i, i + 1] = M - i          # e v_{i+1} = (m - i) v_i
    F[i + 1, i] = i + 1          # f v_i = (i + 1) v_{i+1}
assert (E @ F - F @ E == H).all()
assert np.linalg.matrix_power(E, 3).any() and not np.linalg.matrix_power(E, 4).any()

ALT = ("Two 4 by 4 matrices with rows and columns named v_0 to v_3. The left one, h, has the diagonal 3, 1, -1, -3 and "
       "zeros elsewhere. The right one, e, has the entries 3, 2, 1 one place above the diagonal and zeros elsewhere.")


def matrix(c, k, x0, name):
    s, n = 0.36, len(k)
    for i in range(n):
        c.label((x0 - 0.05, -(i + 0.5) * s), f"v_{i}", pos="left", size="footnotesize")
        c.label((x0 + (i + 0.5) * s, 0.04), f"v_{i}", pos="above", size="footnotesize")
        for j in range(n):
            a, b = x0 + j * s, -(i + 1) * s
            c.polygon([(a, b), (a + s, b), (a + s, b + s), (a, b + s)], color="muted", width=0.4,
                      fill=tint("accent", 0.7) if k[i][j] else None)
            c.label((a + s / 2, b + s / 2), str(k[i][j]), pos="center", size="footnotesize")
    c.label((x0 + n * s / 2, -n * s - 0.06), name, pos="below", size="footnotesize")


@figure("a9-ssla-opening", size=(FULL, 2.1), alt=ALT)
def opening(c):
    matrix(c, H.tolist(), 0, r"h")
    matrix(c, E.tolist(), 2.2, r"e")
