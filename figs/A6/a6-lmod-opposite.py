"""A6, Chapter 1, fig:lmod-opposite. The products of T2(k) and of its opposite ring on the basis e11, e12, e22.

Left: the table of T2(k), with the row factor first, so the entry in row x and column y is xy. Right: the table of
T2(k)^op, whose entry in row x and column y is x * y = yx; it is the transpose of the first table. The program
multiplies the matrices, and checks that the reflection in the anti-diagonal, A -> J A^T J, swaps e11 and e22, fixes
e12, and carries the first table to the second: it maps xy to phi(x) * phi(y).
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

BASIS = {"e_{11}": np.array([[1, 0], [0, 0]]), "e_{12}": np.array([[0, 1], [0, 0]]),
         "e_{22}": np.array([[0, 0], [0, 1]])}
NAMES = list(BASIS)
J = np.array([[0, 1], [1, 0]])


def name_of(m):
    if not m.any():
        return "0"
    hits = [n for n, b in BASIS.items() if (b == m).all()]
    assert len(hits) == 1
    return hits[0]


T = {(x, y): name_of(BASIS[x] @ BASIS[y]) for x in NAMES for y in NAMES}
OP = {(x, y): name_of(BASIS[y] @ BASIS[x]) for x in NAMES for y in NAMES}
assert all(OP[x, y] == T[y, x] for x in NAMES for y in NAMES)          # the transpose of the table
PHI = {n: name_of(J @ BASIS[n].T @ J) for n in NAMES}
assert PHI == {"e_{11}": "e_{22}", "e_{12}": "e_{12}", "e_{22}": "e_{11}"}
PHI["0"] = "0"
assert all(OP[PHI[x], PHI[y]] == PHI[T[x, y]] for x in NAMES for y in NAMES)

ALT = ("Two multiplication tables side by side, each with rows and columns headed e11, e12, e22. Left, for T2(k): "
       "row e11 reads e11, e12, 0; row e12 reads 0, 0, e12; row e22 reads 0, 0, e22. Right, for the opposite ring: "
       "row e11 reads e11, 0, 0; row e12 reads e12, 0, 0; row e22 reads 0, e12, e22. The nonzero entries are "
       "shaded.")

C = 0.75
H = 0.42


def table(c, prod, title):
    for k, n in enumerate(NAMES):
        c.label(((k + 1) * C, 0), n, pos="center", color="accent")
        c.label((0, -(k + 1) * H), n, pos="center", color="accent")
    for i, x in enumerate(NAMES):
        for j, y in enumerate(NAMES):
            cx, cy = (j + 1) * C, -(i + 1) * H
            v = prod[x, y]
            fill = tint("accent", 0.85) if v != "0" else "white"
            c.path([(cx - C / 2, cy - H / 2), (cx + C / 2, cy - H / 2), (cx + C / 2, cy + H / 2),
                    (cx - C / 2, cy + H / 2)], closed=True, fill=fill, color="light", width=0.4)
            c.label((cx, cy), v, pos="center")
    c.segment((C / 2, H / 2), (C / 2, -3.5 * H), color="ink", width=0.5)
    c.segment((-C / 2, -H / 2), (3.5 * C, -H / 2), color="ink", width=0.5)
    c.caption = title


@figure("a6-lmod-opposite", size=(FULL, 1.6), panels=2, alt=ALT)
def opposite(a, b):
    table(a, T, r"$T_2(k)$: $xy$")
    table(b, OP, r"$T_2(k)^{\mathrm{op}}$: $x * y = yx$")
