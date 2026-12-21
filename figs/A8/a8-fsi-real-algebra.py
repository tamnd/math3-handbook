"""A8, Chapter 10, fig:fsi-real-algebra. The blocks of R[Q_8] and of C[Q_8].

From the indicators 1, 1, 1, 1, -1 of Q_8 and the degrees 1, 1, 1, 1, 2, the program forms the real blocks: R for a
character of real type of degree d gives M_d(R), and H for the character psi of quaternionic type gives M_{d/2}(H).
It checks that the real dimensions are 1, 1, 1, 1, 4 with sum 8 = |Q_8|, that the complex blocks M_d(C) have complex
dimensions 1, 1, 1, 1, 4 with sum 8, and that H tensor C has the complex dimension 4 of M_2(C). It also checks that the
quaternion units, as the matrices sigma(1), sigma(i), sigma(j), sigma(k), are linearly independent over C, so that
H spans M_2(C) over C.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

NU = [1, 1, 1, 1, -1]
DEG = [1, 1, 1, 1, 2]
REAL = []
for n, d in zip(NU, DEG):
    assert n in (1, -1)
    REAL.append(("\\mathbb{R}", d * d) if n == 1 else ("\\mathbb{H}", 4 * (d // 2) ** 2))
assert [dim for _, dim in REAL] == [1, 1, 1, 1, 4] and sum(dim for _, dim in REAL) == 8
COMPLEX = [d * d for d in DEG]
assert COMPLEX == [1, 1, 1, 1, 4] and sum(COMPLEX) == 8
SI, SJ = np.array([[1j, 0], [0, -1j]]), np.array([[0, 1], [-1, 0]], dtype=complex)
UNITS = [np.eye(2), SI, SJ, SI @ SJ]
assert np.linalg.matrix_rank(np.array([u.ravel() for u in UNITS])) == 4

ALT = ("Top row: R of Q 8 as four small squares labelled R and one square twice as wide labelled H; the real "
       "dimensions are 1, 1, 1, 1 and 4, with sum 8. Bottom row: C of Q 8 as four small squares labelled C and one "
       "two by two grid labelled M 2 of C; the complex dimensions are again 1, 1, 1, 1 and 4. Arrows go down from "
       "each block to the block it becomes over C.")

U = 0.7


def block(c, x, y, side, fill, edge, name, grid=False):
    c.path([(x, y), (x + side, y), (x + side, y + side), (x, y + side)], color=edge, width=0.7, closed=True,
           fill=fill)
    if grid:
        c.segment((x + side / 2, y), (x + side / 2, y + side), color=edge, width=0.4)
        c.segment((x, y + side / 2), (x + side, y + side / 2), color=edge, width=0.4)
    if grid:
        for dx in (0.25, 0.75):
            for dy in (0.25, 0.75):
                c.label((x + dx * side, y + dy * side), "\\mathbb{C}", pos="center", size="scriptsize")
    if name:
        c.label((x + side / 2, y + side / 2), name, pos="center", size="footnotesize")


@figure("a8-fsi-real-algebra", size=(FULL, 2.6), alt=ALT)
def real_algebra(c):
    gap = 0.45
    ytop, ybot = 2.4, 0.0
    x = 0.0
    for k, ((name, dim), cd) in enumerate(zip(REAL, COMPLEX)):
        side = U if dim == 1 else 2 * U
        quat = name == "\\mathbb{H}"
        block(c, x, ytop, side, tint("accent", 0.6 if quat else 0.88), "accent" if quat else "ink", name)
        block(c, x, ybot, side, tint("accent", 0.6 if quat else 0.88), "accent" if quat else "ink",
              "\\mathbb{C}" if cd == 1 else "", grid=cd > 1)
        c.arrow((x + side / 2, ytop - 0.1), (x + side / 2, ybot + side + 0.1), color="muted", width=0.5)
        x += side + gap
    c.label((x + 0.1, ytop + U), "\\mathbb{R}[Q_8] \\cong \\mathbb{R}^4 \\times \\mathbb{H}", pos="right",
            size="footnotesize")
    c.label((x + 0.1, ybot + U), "\\mathbb{C}[Q_8] \\cong \\mathbb{C}^4 \\times M_2(\\mathbb{C})", pos="right",
            size="footnotesize")
    c.label((x + 0.1, ytop + 0.15), "\\dim_{\\mathbb{R}} = 1 + 1 + 1 + 1 + 4 = 8", pos="right", size="scriptsize",
            color="muted")
    c.label((x + 0.1, ybot + 0.15), "\\dim_{\\mathbb{C}} = 1 + 1 + 1 + 1 + 4 = 8", pos="right", size="scriptsize",
            color="muted")
    c.label((x - gap - U, ybot - 0.3), "M_2(\\mathbb{C})", pos="center", size="footnotesize")
    c.label((x - gap - U - 0.1, (ytop + ybot + 2 * U) / 2), "\\otimes_{\\mathbb{R}} \\mathbb{C}", pos="left",
            size="scriptsize", color="muted")
