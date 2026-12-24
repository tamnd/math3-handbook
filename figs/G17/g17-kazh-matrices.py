"""G17, Chapter 8, fig:kazh-matrices.

The places of the three copies of Z^2 x SL(2, Z) in SL(3, Z). The program checks with products of elementary matrices
that the places in the column j are closed under conjugation by the light block.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint


def e(i, j, k=1):
    m = np.eye(3, dtype=int)
    m[i, j] = k
    return m


DARK = {j: [(i, j) for i in range(3) if i != j] for j in range(3)}
LIGHT = {j: [(a, b) for a in range(3) for b in range(3) if a != j and b != j] for j in range(3)}
for j in range(3):
    for a, b in LIGHT[j]:
        for i, _ in DARK[j]:
            if a != b:
                m = e(a, b) @ e(i, j) @ e(a, b, -1) - np.eye(3, dtype=int)
                assert all((p, q) in DARK[j] for p, q in zip(*np.nonzero(m)))
assert {c for j in range(3) for c in DARK[j]} == {(i, j) for i in range(3) for j in range(3) if i != j}
ALT = ("Three square tables with three rows and three columns, for j = 1, 2 and 3. In each table the column j has "
       "two strongly shaded places with a star and a 1 on the diagonal. The four places outside the row j and the "
       "column j are weakly shaded and have a star. The other two places of the row j have a 0.")


@figure("g17-kazh-matrices", size=(FULL, 1.65), panels=3, alt=ALT)
def matrices(*panels):
    for j, c in enumerate(panels):
        c.view(-0.3, 3.3, -0.05, 3.05)
        for a in range(3):
            for b in range(3):
                x, y = b, 2 - a
                shade = 0.5 if (a, b) in DARK[j] else 0.87
                c.path([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], closed=True, color="muted", width=0.5,
                       fill=tint("accent", shade) if (a, b) in DARK[j] + LIGHT[j] else None)
                name = "*" if (a, b) in DARK[j] + LIGHT[j] else "1" if a == b else "0"
                c.label((x + 0.5, y + 0.5), name, pos="center", gap=0)
        c.caption = f"$j = {j + 1}$"
