"""F14, Chapter 11, fig:tnag-coalgebra. The pieces of the category of nilpotent maps, their algebras and coalgebras.

The program checks for n = 1, 2, 3 that the dual of the product of K[N]/(N^n) is Delta(d_k) = sum d_i (x) d_(k-i), and
that these coproducts agree on the smaller coalgebra.
"""

import numpy as np

from mhb.figlib import FULL, figure, style


def coproduct(n):
    """The array C with Delta(d_k) = sum C[k, i, j] d_i (x) d_j: the coefficient of N^k in N^i N^j."""
    return np.array([[[int(i + j == k) for j in range(n)] for i in range(n)] for k in range(n)])


for n in (1, 2, 3):
    big = coproduct(3)
    assert (big[:n, :n, :n] == coproduct(n)).all() and not big[:n, n:, :].any() and not big[:n, :, n:].any()

ALT = ("Three columns. Left: three boxes inside each other for the subcategories of X_1, X_2 and X_3. They hold one dot, a "
       "chain of two dots with one arrow N, and a chain of three dots with two arrows N. Middle: a column of the algebras K "
       "above, K[N]/(N^2) in the middle and K[N]/(N^3) below, with arrows that go up. Right: three boxes inside each other for "
       "the coalgebras. The smallest holds d_0, the next one holds also d_1, and the largest one holds also d_2.")


@figure("f14-tnag-coalgebra", size=(FULL, 2.5), alt=ALT)
def coalgebra(a):
    y = (0.0, -1.3, -2.6)
    for i in (2, 1, 0):
        a.rounded_rect(-0.62 - 0.17 * i, y[i] - 0.45 - 0.05 * i, 2.75 + 0.17 * i, 0.5 + 0.17 * i, 0.15,
                       color="accent" if i == 0 else "muted", width=style.AXIS)
        a.rounded_rect(10.2 - 0.17 * i, y[i] - 0.45 - 0.05 * i, 12.6 + 0.17 * i, 0.5 + 0.17 * i, 0.15,
                       color="accent" if i == 0 else "muted", width=style.AXIS)
    for i in range(3):
        a.label((-0.2, y[i]), f"X_{i + 1}", pos="center", size="small")
        for k in range(i + 1):
            a.point((0.6 + 0.85 * k, y[i]), color="ink", r=1.8)
            if k:
                a.path([(0.6 + 0.85 * (k - 1) + 0.12, y[i]), (0.6 + 0.85 * k - 0.12, y[i])], color="ink",
                       width=style.VECTOR, arrow="->")
                a.label((0.6 + 0.85 * (k - 0.5), y[i]), "N", pos="above", size="footnotesize")
        a.label((6.5, y[i]), ("K", "K[N]/(N^2)", "K[N]/(N^3)")[i], pos="center", size="small")
        if i:
            a.path([(6.5, y[i] + 0.32), (6.5, y[i - 1] - 0.32)], color="ink", width=style.VECTOR, arrow="->")
        a.label((11.4, y[i]), f"d_{i}", pos="center", size="small")
    a.label((1.1, 1.3), r"\langle X_1 \rangle \subset \langle X_2 \rangle \subset \langle X_3 \rangle", pos="center",
            size="small", color="accent")
    a.label((6.5, 1.3), r"A_{X_1} \leftarrow A_{X_2} \leftarrow A_{X_3}", pos="center", size="small", color="accent")
    a.label((11.4, 1.3), r"B_{X_1} \subset B_{X_2} \subset B_{X_3}", pos="center", size="small", color="accent")
