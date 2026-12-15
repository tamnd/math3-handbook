"""A2, Chapter 7, fig:rcf-companion-shape. The companion matrix of p = x^4 + a_3 x^3 + a_2 x^2 + a_1 x + a_0.

A 4 x 4 grid. The ones below the diagonal are in the accent colour, and the last column, with the negated
coefficients, is shaded. Over each column is the basis vector that the column is the image of. The method: the program
builds C(p) for sample coefficients and checks C e_i = e_{i+1} for i < 4 and that p(C) = 0.
"""

import numpy as np

from mhb.figlib import WIDE, figure

a = [5, -3, 2, 7]                                    # sample a_0, a_1, a_2, a_3 for the checks
C = np.zeros((4, 4), dtype=int)
for i in range(1, 4):
    C[i, i - 1] = 1
C[:, 3] = [-x for x in a]
E = np.eye(4, dtype=int)
for i in range(3):
    assert (C @ E[i] == E[i + 1]).all()
P = np.linalg.matrix_power
assert not (P(C, 4) + a[3] * P(C, 3) + a[2] * P(C, 2) + a[1] * C + a[0] * np.eye(4, dtype=int)).any()

ALT = ("A 4 by 4 grid. Ones lie directly below the diagonal, in colour. The last column is shaded and holds minus "
       "a0, minus a1, minus a2, minus a3. All the other entries are 0. Over the columns: C e1 = e2, C e2 = e3, "
       "C e3 = e4, and C e4.")

S = 0.62


@figure("a2-rcf-companion-shape", size=(WIDE, 2.7), alt=ALT)
def companion_shape(c):
    c.region([(3 * S, 0), (4 * S, 0), (4 * S, -4 * S), (3 * S, -4 * S)], color="accent", edge="accent")
    c.polygon([(0, 0), (4 * S, 0), (4 * S, -4 * S), (0, -4 * S)], color="muted", width=0.4)
    for i in range(4):
        for j in range(4):
            ctr = ((j + 0.5) * S, -(i + 0.5) * S)
            if j == 3:
                c.label(ctr, f"-a_{i}", pos="center", size="footnotesize")
            elif i == j + 1:
                c.label(ctr, "1", pos="center", size="footnotesize", color="accent")
            else:
                c.label(ctr, "0", pos="center", size="scriptsize", color="muted")
    heads = ["e_2", "e_3", "e_4", r"Ce_4"]
    for j, h in enumerate(heads):
        txt = f"Ce_{j + 1} = {h}" if j < 3 else h
        c.label(((j + 0.5) * S, 0), txt, pos="above", size="scriptsize", gap=4 + 9 * (j % 2))
