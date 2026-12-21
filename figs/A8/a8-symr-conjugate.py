"""A8, Chapter 8, fig:symr-conjugate. The diagram of (4, 2, 1) and its reflection, the diagram of (3, 2, 1, 1).

The program computes the conjugate partition from the column lengths, checks that (4, 2, 1)' = (3, 2, 1, 1) and that
conjugating twice gives (4, 2, 1) back. It reflects each box (i, j) to (j, i), checks that the boxes of (4, 2, 1) go
exactly to the boxes of (3, 2, 1, 1), and that the boxes on the diagonal are (1, 1) and (2, 2), which stay in place.
"""

from mhb.figlib import FULL, figure, tint

LAM = (4, 2, 1)


def conjugate(lam):
    return tuple(sum(1 for x in lam if x > j) for j in range(lam[0]))


def boxes(lam):
    return {(i, j) for i, r in enumerate(lam) for j in range(r)}


MU = conjugate(LAM)
assert MU == (3, 2, 1, 1) and conjugate(MU) == LAM
assert {(j, i) for (i, j) in boxes(LAM)} == boxes(MU)
DIAG = sorted((i, j) for (i, j) in boxes(LAM) if i == j)
assert DIAG == [(0, 0), (1, 1)]

ALT = ("Two Young diagrams. The left one is (4, 2, 1), with rows of 4, 2 and 1 boxes and a dashed diagonal line from "
       "its top left corner. The right one is its reflection in the diagonal, (3, 2, 1, 1). In both, a dashed diagonal "
       "line runs from the top left corner and the two boxes on the diagonal are tinted darker. An arrow from left to right is labeled with the reflection.")


def draw(c, x0, lam, name):
    b = 0.6
    for (i, j) in sorted(boxes(lam)):
        x, y = x0 + j * b, -i * b
        k = 0.45 if i == j else 0.85
        c.polygon([(x, y), (x + b, y), (x + b, y - b), (x, y - b)], fill=tint("accent", k), color="ink", width=0.8)
    c.segment((x0, 0), (x0 + 2.6 * b, -2.6 * b), color="muted", width=0.6, dash="dashed")
    c.label((x0 + 1.2 * b, -4.0 * b - 0.3), name, pos="center", size="small")


@figure("a8-symr-conjugate", size=(FULL, 1.9), alt=ALT)
def conj(c):
    draw(c, 0.0, LAM, r"\lambda = (4, 2, 1)")
    draw(c, 6.0, MU, r"\lambda' = (3, 2, 1, 1)")
    c.arrow((3.0, -0.9), (5.4, -0.9), color="ink", width=0.8, label=r"\text{reflect}", pos="above", at=0.5)
